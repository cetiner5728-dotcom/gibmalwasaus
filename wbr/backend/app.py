#!/usr/bin/env python3
"""WBR backend bridge with asynchronous, token-protected provider sync jobs."""
import hashlib
import json
import os
import re
import threading
import urllib.request
import urllib.error
from datetime import datetime, timezone, date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

DATA = Path(os.environ.get("WBR_DATA_DIR", "data"))
SPORTAPI_KEY = os.environ.get("SPORTAPI_API_KEY", "")
MOVIODDS_KEY = os.environ.get("MOVIODDS_API_KEY", "")
PUNTERSEDGE_KEY = os.environ.get("PUNTERSEDGE_API_KEY", "")
SYNC_TOKEN = os.environ.get("WBR_SYNC_TOKEN", "")

# Jobs are deliberately process-local: Render restarts must not pretend that an
# in-memory job survived. Completed results are also written to last_sync.json.
JOBS = {}
JOBS_LOCK = threading.RLock()
ACTIVE_JOB_ID = None
MAX_RETAINED_JOBS = 100


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def read_json(name, default):
    try:
        with (DATA / name).open("r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_json(name, value):
    DATA.mkdir(parents=True, exist_ok=True)
    target = DATA / name
    tmp = DATA / (name + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    tmp.replace(target)


def merge_matches_without_deleting(existing, incoming):
    """Append/update fetched provider rows while retaining every existing row."""
    if not isinstance(existing, list):
        existing = []
    if not isinstance(incoming, list):
        incoming = []
    merged = list(existing)
    positions = {}
    for index, item in enumerate(merged):
        if not isinstance(item, dict):
            continue
        provider = str(item.get("source") or item.get("provider") or "unknown").lower()
        match_id = item.get("provider_match_id") or item.get("id") or item.get("fixture_id")
        if match_id is not None:
            positions[(provider, str(match_id))] = index
    for item in incoming:
        if not isinstance(item, dict):
            continue
        provider = str(item.get("source") or item.get("provider") or "unknown").lower()
        match_id = item.get("provider_match_id") or item.get("id") or item.get("fixture_id")
        if match_id is None:
            # Stable fallback avoids adding the same id-less row on every sync.
            identity = hashlib.sha256(json.dumps(item, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
            key = (provider, identity)
        else:
            key = (provider, str(match_id))
        if key in positions:
            old_index = positions[key]
            merged[old_index] = {**merged[old_index], **item}
        else:
            positions[key] = len(merged)
            merged.append(item)
    return merged


def fetch_json(url, headers):
    req = urllib.request.Request(url, headers=headers, method="GET")
    with urllib.request.urlopen(req, timeout=25) as response:
        body = response.read()
        return json.loads(body.decode("utf-8")), dict(response.headers)


def provider_status():
    catalog = json.loads((Path(__file__).parent / "provider_catalog.json").read_text(encoding="utf-8"))
    items = []
    for p in catalog["providers"]:
        env = p.get("secret_env")
        configured = bool(os.environ.get(env, "")) if env else None
        status = "PENDING_IMPLEMENTATION"
        if p["integration_status"] in ("adapter_present_unverified", "adapter_present_catalogue_test_only"):
            status = ("READY_TO_TEST" if configured else "MISSING_SERVER_SECRET") if p["integration_status"] == "adapter_present_unverified" else ("CATALOGUE_TEST_READY" if configured else "MISSING_SERVER_SECRET")
        elif p["integration_status"] == "verify_docs":
            status = "DOCUMENTATION_REVIEW_REQUIRED"
        items.append({"provider":p["name"],"configured":configured,"scope":p["scope"],"integration_status":p["integration_status"],"status":status})
    return {"providers":items,"sync_protected":bool(SYNC_TOKEN),"storage":"ephemeral_render_filesystem","note":"Provider registry is retained. Render Free filesystem data is ephemeral; use persistent storage for durable files."}


def perform_sync(body):
    target_date = str(body.get("date") or date.today().isoformat())
    try:
        date.fromisoformat(target_date)
    except ValueError:
        raise ValueError("invalid_date")

    result = {"date":target_date,"retrieved_at_utc":utc_now(),"providers":[]}
    if body.get("sportapi", True):
        if not SPORTAPI_KEY:
            result["providers"].append({"provider":"SportAPI.ai","status":"MISSING_SERVER_SECRET"})
        else:
            try:
                payload, headers = fetch_json(
                    "https://sportapi.ai/api/fixtures/date/" + target_date,
                    {"X-Api-Key":SPORTAPI_KEY,"Accept":"application/json"},
                )
                fixtures = payload.get("data") if isinstance(payload,dict) else payload
                if fixtures is None and isinstance(payload,dict):
                    fixtures = payload.get("fixtures", [])
                if not isinstance(fixtures,list):
                    fixtures = []
                for item in fixtures:
                    if isinstance(item,dict):
                        item.setdefault("source","SportAPI.ai")
                        item.setdefault("retrieved_at_utc",result["retrieved_at_utc"])
                        item.setdefault("provider_match_id",item.get("id"))
                # Critical safety invariant: never replace the historical corpus
                # with a date-scoped provider response.
                previous = read_json("matches.json", [])
                merged = merge_matches_without_deleting(previous, fixtures)
                write_json("matches.json", merged)
                result["providers"].append({
                    "provider":"SportAPI.ai","status":"OK","fixtures":len(fixtures),
                    "stored_total":len(merged),
                    "new_or_updated":max(0,len(merged)-len(previous)),
                    "rate_limit_remaining":headers.get("X-RateLimit-Remaining"),
                })
            except urllib.error.HTTPError as e:
                result["providers"].append({"provider":"SportAPI.ai","status":"HTTP_ERROR","http_status":e.code,"message":e.read(500).decode("utf-8","replace")})
            except Exception as e:
                result["providers"].append({"provider":"SportAPI.ai","status":"ERROR","message":str(e)[:300]})

    if body.get("puntersedge", True):
        if not PUNTERSEDGE_KEY:
            result["providers"].append({"provider":"PuntersEdge","status":"MISSING_SERVER_SECRET"})
        else:
            try:
                payload, headers = fetch_json("https://api.puntersedge.online/v1/sports", {"X-API-Key":PUNTERSEDGE_KEY,"Accept":"application/json"})
                if not isinstance(payload,list):
                    raise ValueError("Unexpected sports catalogue response")
                write_json("puntersedge_sports.json",{"retrieved_at_utc":result["retrieved_at_utc"],"sports":payload})
                result["providers"].append({"provider":"PuntersEdge","status":"OK","sports_count":len(payload),"credits_remaining":headers.get("X-Credits-Remaining"),"credits_used":headers.get("X-Credits-Used"),"note":"Catalogue only; no odds markets requested, no credits spent beyond catalogue endpoint."})
            except urllib.error.HTTPError as e:
                result["providers"].append({"provider":"PuntersEdge","status":"HTTP_ERROR","http_status":e.code,"message":e.read(500).decode("utf-8","replace")})
            except Exception as e:
                result["providers"].append({"provider":"PuntersEdge","status":"ERROR","message":str(e)[:300]})

    if body.get("moviodds", True):
        if not MOVIODDS_KEY:
            result["providers"].append({"provider":"MoviOdds","status":"MISSING_SERVER_SECRET"})
        else:
            try:
                payload, headers = fetch_json("https://moviodds.com/odds?sport=soccer", {"X-API-Key":MOVIODDS_KEY,"Accept":"application/json"})
                write_json("moviodds_raw.json",{"retrieved_at_utc":result["retrieved_at_utc"],"payload":payload})
                result["providers"].append({"provider":"MoviOdds","status":"OK_RAW_ARCHIVED","note":"Raw payload archived; market normalization pending."})
            except urllib.error.HTTPError as e:
                result["providers"].append({"provider":"MoviOdds","status":"HTTP_ERROR","http_status":e.code,"message":e.read(500).decode("utf-8","replace")})
            except Exception as e:
                result["providers"].append({"provider":"MoviOdds","status":"ERROR","message":str(e)[:300]})

    result["finished_at_utc"] = utc_now()
    write_json("last_sync.json", result)
    return result


def execute_job(job_id, body):
    global ACTIVE_JOB_ID
    with JOBS_LOCK:
        JOBS[job_id]["status"] = "RUNNING"
        JOBS[job_id]["started_at_utc"] = utc_now()
    try:
        result = perform_sync(body)
        with JOBS_LOCK:
            JOBS[job_id].update({"status":"COMPLETED","result":result,"finished_at_utc":utc_now()})
    except Exception as exc:
        failure = {"message":str(exc)[:500],"error":"sync_failed"}
        with JOBS_LOCK:
            JOBS[job_id].update({"status":"FAILED","result":failure,"finished_at_utc":utc_now()})
    finally:
        with JOBS_LOCK:
            if ACTIVE_JOB_ID == job_id:
                ACTIVE_JOB_ID = None
            finished = [key for key, value in JOBS.items() if value.get("status") in ("COMPLETED","FAILED")]
            for old_id in finished[:-MAX_RETAINED_JOBS]:
                JOBS.pop(old_id, None)


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-WBR-Sync-Token")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        try:
            self.wfile.write(raw)
        except (BrokenPipeError, ConnectionResetError):
            # Client disconnects must not interrupt a background sync job.
            pass

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-WBR-Sync-Token")
        self.end_headers()

    def do_GET(self):
        path = urlparse(self.path).path.rstrip("/") or "/"
        job_match = re.fullmatch(r"/api/v1/sync/jobs/([A-Za-z0-9_-]+)", path)
        if job_match:
            if not SYNC_TOKEN:
                return self._send(503, {"error":"sync_disabled"})
            if self.headers.get("X-WBR-Sync-Token","") != SYNC_TOKEN:
                return self._send(401, {"error":"unauthorized"})
            with JOBS_LOCK:
                job = JOBS.get(job_match.group(1))
                snapshot = dict(job) if job else None
            if snapshot is None:
                return self._send(404, {"error":"job_not_found","message":"Sync job is unknown or the backend restarted."})
            return self._send(200, snapshot)

        routes = {
            "/health": lambda: {"status":"ok","service":"wbr-backend","mode":"provider-ready","data_dir_exists":DATA.exists()},
            "/api/v1/health": lambda: {"status":"ok","service":"wbr-backend","mode":"provider-ready","data_dir_exists":DATA.exists()},
            "/api/v1/sources": lambda: read_json("sources.json", []),
            "/api/v1/matches": lambda: read_json("matches.json", []),
            "/api/v1/odds": lambda: read_json("odds.json", []),
            "/api/v1/forecasts": lambda: read_json("forecasts.json", []),
            "/api/v1/providers": lambda: provider_status(),
            "/api/v1/provider-status": lambda: provider_status(),
            "/api/v1/matches/canonical": lambda: read_json("canonical_matches.json", []),
            "/api/v1/odds/matched": lambda: {"odds":read_json("matched_odds.json", []),"matched_count":0,"unmatched_count":0,"status":"NO_IMPORTED_DATA"},
        }
        if path not in routes:
            return self._send(404, {"error":"not_found","path":path})
        return self._send(200, routes[path]())

    def do_POST(self):
        global ACTIVE_JOB_ID
        path = urlparse(self.path).path.rstrip("/")
        if path != "/api/v1/sync":
            return self._send(404, {"error":"not_found","path":path})
        if not SYNC_TOKEN:
            return self._send(503, {"error":"sync_disabled","message":"Set WBR_SYNC_TOKEN in Render first."})
        if self.headers.get("X-WBR-Sync-Token","") != SYNC_TOKEN:
            return self._send(401, {"error":"unauthorized"})
        try:
            length = int(self.headers.get("Content-Length","0"))
            if length < 0 or length > 4096:
                return self._send(413, {"error":"payload_too_large"})
            body = json.loads(self.rfile.read(length) or b"{}")
            if not isinstance(body, dict):
                raise ValueError("JSON body must be an object")
            target_date = str(body.get("date") or date.today().isoformat())
            date.fromisoformat(target_date)
        except ValueError as exc:
            return self._send(400, {"error":"invalid_request","message":str(exc)[:200]})
        except Exception:
            return self._send(400, {"error":"invalid_json"})

        with JOBS_LOCK:
            if ACTIVE_JOB_ID and ACTIVE_JOB_ID in JOBS:
                active = JOBS[ACTIVE_JOB_ID]
                return self._send(202, {
                    "job_id":ACTIVE_JOB_ID,
                    "status":active["status"],
                    "status_url":"/api/v1/sync/jobs/" + ACTIVE_JOB_ID,
                    "message":"A WBR sync job is already active; returning its status.",
                    "deduplicated":True,
                })
            job_id = __import__("uuid").uuid4().hex
            JOBS[job_id] = {
                "job_id":job_id,"status":"QUEUED","created_at_utc":utc_now(),
                "started_at_utc":None,"finished_at_utc":None,"result":None,
            }
            ACTIVE_JOB_ID = job_id

        worker = threading.Thread(target=execute_job, args=(job_id, body), daemon=True, name="wbr-sync-" + job_id[:8])
        worker.start()
        return self._send(202, {
            "job_id":job_id,
            "status":"QUEUED",
            "status_url":"/api/v1/sync/jobs/" + job_id,
            "message":"WBR sync accepted and running in the background.",
        })

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT","10000"))), Handler).serve_forever()
