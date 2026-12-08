#!/usr/bin/env python3
"""WBR backend bridge with server-side provider sync. No synthetic data."""
import json, os, csv, io, re, time, threading, uuid, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone, date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs, urlencode
import zipfile

# Load the small runtime bundle uploaded beside app.py. Only known backend
# module paths are extracted; no archive paths can escape this directory.
_BACKEND_DIR = Path(__file__).resolve().parent
_MODULE_BUNDLE = _BACKEND_DIR / "wbr_backend_modules.zip"
if _MODULE_BUNDLE.is_file():
    with zipfile.ZipFile(_MODULE_BUNDLE) as _bundle:
        for _name in _bundle.namelist():
            _target = Path(_name)
            if _target.is_absolute() or ".." in _target.parts:
                raise RuntimeError("Unsafe path in WBR module bundle")
            if not (_name.startswith("wbr_sources/") or (_target.name.startswith("wbr_") and _target.suffix == ".py") or _name == "provider_registry.json"):
                raise RuntimeError("Unexpected file in WBR module bundle: " + _name)
            _dest = _BACKEND_DIR / _target
            _dest.parent.mkdir(parents=True, exist_ok=True)
            _dest.write_bytes(_bundle.read(_name))
from wbr_sync_coordinator import apply_provider_batches
# Indexed canonical resolver: patch the module used by the provider-batch
# coordinator (wbr_canonical), not the separate schedule materializer.
try:
    import wbr_canonical as _canonical_module
    import wbr_sync_coordinator as _sync_coordinator_module

    def _wbr_indexed_resolve_matches(
        records, crosswalk=None, tolerance_minutes=5, competition_registry=None
    ):
        from hashlib import sha256 as _sha256

        crosswalk = crosswalk or {}
        groups = []
        unresolved = []
        groups_by_id = {}
        groups_by_key = {}
        _match_key = _canonical_module._match_key
        _utc = _canonical_module._utc
        _detect_conflicts = _canonical_module.detect_conflicts

        for record in records:
            provider_key = record.get("provider_match_key")
            if provider_key and provider_key in crosswalk:
                match_id = crosswalk[provider_key]
                target = groups_by_id.get(match_id)
                if target is None:
                    target = {"wbr_match_id": match_id, "provider_records": []}
                    groups.append(target)
                    groups_by_id[match_id] = target
                was_empty = not target["provider_records"]
                target["provider_records"].append(record)
                if was_empty:
                    key = _match_key(record, tolerance_minutes, competition_registry)
                    if key is not None:
                        groups_by_key.setdefault(key, []).append(target)
                continue

            key = _match_key(record, tolerance_minutes, competition_registry)
            if key is None:
                unresolved.append({
                    "reason": "MISSING_IDENTITY_FIELDS",
                    "provider": record.get("provider_name"),
                    "provider_match_key": provider_key,
                })
                continue

            found = None
            # The identity key contains sport, season, competition and both teams.
            # Only inspect candidates in that exact bucket, not every existing group.
            for group in groups_by_key.get(key, ()):
                first = group["provider_records"][0]
                first_time = _utc(first.get("kickoff_utc"))
                record_time = _utc(record.get("kickoff_utc"))
                if first_time and record_time and abs(
                    (first_time - record_time).total_seconds()
                ) <= tolerance_minutes * 60:
                    if first.get("provider_name") == record.get("provider_name"):
                        if first.get("provider_match_key") == provider_key:
                            found = group
                        else:
                            continue
                    else:
                        found = group
                    break

            if found is None:
                match_id = "wbr_" + _sha256(
                    "|".join(map(str, key)).encode()
                ).hexdigest()[:16]
                found = {"wbr_match_id": match_id, "provider_records": []}
                groups.append(found)
                groups_by_id.setdefault(match_id, found)
                groups_by_key.setdefault(key, []).append(found)
            found["provider_records"].append(record)

        for group in groups:
            records_in_group = group["provider_records"]
            group["provider_keys"] = sorted({
                item["provider_match_key"] for item in records_in_group
                if item.get("provider_match_key")
            })
            group["providers"] = sorted({
                item["provider_name"] for item in records_in_group
            })
            group["conflicts"] = _detect_conflicts(records_in_group)

        return {"matches": groups, "unresolved": unresolved}

    _canonical_module.resolve_matches = _wbr_indexed_resolve_matches
    # The coordinator may have imported resolve_matches directly before this
    # patch. Replace any such alias too, so the optimized resolver is actually used.
    _patched_aliases = []
    for _name, _value in vars(_sync_coordinator_module).items():
        if (
            getattr(_value, "__name__", None) == "resolve_matches"
            and getattr(_value, "__module__", None) == _canonical_module.__name__
        ):
            setattr(_sync_coordinator_module, _name, _wbr_indexed_resolve_matches)
            _patched_aliases.append(_name)
    print("WBR_INDEXED_MATCH_RESOLVER_ENABLED aliases=" + ",".join(_patched_aliases), flush=True)
except Exception as _resolver_patch_error:
    print("WBR_INDEXED_MATCH_RESOLVER_FAILED " + str(_resolver_patch_error)[:200], flush=True)
from wbr_sources.espn import normalize_response as normalize_espn_response
from wbr_sources.fixture_csv import normalize_csv
from wbr_moviodds_pipeline import process_moviodds_payload
from wbr_odds_radar import build_odds_radar
from wbr_keyless_intelligence import fetch_sleeper, fetch_opendota, fetch_stadium_weather, fetch_transfermarkt_news

DATA = Path(os.environ.get("WBR_DATA_DIR", "data"))
SPORTAPI_KEY = os.environ.get("SPORTAPI_API_KEY", "") or os.environ.get("SPORTAPI_KEY", "")
API_FOOTBALL_KEY = os.environ.get("APIFOOTBALL_API_KEY", "") or os.environ.get("API_FOOTBALL_KEY", "") or os.environ.get("APISPORTS_KEY", "")
FOOTBALL_DATA_KEY = os.environ.get("FOOTBALL_DATA_ORG_API_KEY", "") or os.environ.get("FOOTBALL_DATA_API_KEY", "") or os.environ.get("FOOTBALL_DATA_TOKEN", "")
API_NINJAS_KEY = os.environ.get("API_NINJAS_API_KEY", "") or os.environ.get("API_NINJAS_KEY", "")
MOVIODDS_KEY = os.environ.get("MOVIODDS_API_KEY", "")
PUNTERSEDGE_KEY = os.environ.get("PUNTERSEDGE_API_KEY", "")
SYNC_TOKEN = os.environ.get("WBR_SYNC_TOKEN", "")
ESPN_LEAGUES = [x.strip() for x in os.environ.get("WBR_ESPN_LEAGUES", "eng.1,esp.1,ger.1,ita.1,fra.1,usa.1").split(",") if x.strip()]
MAX_IMPORT_BYTES = 4 * 1024 * 1024

SYNC_JOBS = {}
SYNC_JOBS_LOCK = threading.RLock()
ACTIVE_SYNC_JOB_ID = None
MAX_SYNC_JOBS = 100
CANONICAL_MATCHES_CACHE = None
CANONICAL_MATCHES_CACHE_AT = 0.0
CANONICAL_MATCHES_CACHE_LOCK = threading.Lock()

def get_canonical_matches_cached():
    global CANONICAL_MATCHES_CACHE, CANONICAL_MATCHES_CACHE_AT
    with CANONICAL_MATCHES_CACHE_LOCK:
        now = time.monotonic()
        if CANONICAL_MATCHES_CACHE is not None and now - CANONICAL_MATCHES_CACHE_AT < 30:
            return CANONICAL_MATCHES_CACHE
        records = read_json("canonical_matches.json", [])
        if not isinstance(records, list):
            raise RuntimeError("canonical_matches.json is not an array")
        CANONICAL_MATCHES_CACHE = records
        CANONICAL_MATCHES_CACHE_AT = now
        return records

def rebuild_canonical(matches):
    from wbr_canonical_schedule import build_canonical_schedule
    return build_canonical_schedule(matches)

def persist_fixture_batches(batches, stamp):
    global CANONICAL_MATCHES_CACHE, CANONICAL_MATCHES_CACHE_AT
    started = time.monotonic()
    stage = "read_existing_matches"
    try:
        print(json.dumps({"event":"wbr_fixture_merge_stage","stage":stage,"incoming_batches":len(batches)}, ensure_ascii=False), flush=True)
        existing = read_json("matches.json", [])
        print(json.dumps({"event":"wbr_fixture_merge_stage_done","stage":stage,"existing_matches":len(existing)}, ensure_ascii=False), flush=True)

        stage = "apply_provider_batches"
        applied = apply_provider_batches(existing, batches)
        matches = applied["matches"]
        canonical = applied["canonical_schedule"]
        canonical_matches = canonical.get("matches", [])
        print(json.dumps({"event":"wbr_fixture_merge_stage_done","stage":stage,
            "source_matches":len(matches),"canonical_matches":len(canonical_matches),
            "provider_count":applied.get("provider_count")}, ensure_ascii=False), flush=True)

        # Keep the full match corpus in its dedicated chunked resources. The
        # canonical schedule report is metadata/diagnostics only: embedding the
        # complete 4k+ match array a second time in one JSONB row makes Supabase
        # time out while parsing/upserting the oversized payload.
        canonical_report = dict(canonical) if isinstance(canonical, dict) else {}
        canonical_report.pop("matches", None)
        canonical_report["matches_count"] = len(canonical_matches)
        canonical_report["matches_resource"] = "canonical_matches.json"

        for name, value in (
            ("matches.json", matches),
            ("canonical_matches.json", canonical_matches),
            ("canonical_schedule_report.json", canonical_report),
        ):
            stage = "write:" + name
            count = len(value) if isinstance(value, list) else None
            print(json.dumps({"event":"wbr_fixture_merge_stage","stage":stage,"records":count}, ensure_ascii=False), flush=True)
            write_json(name, value)
            print(json.dumps({"event":"wbr_fixture_merge_stage_done","stage":stage,
                "records":count,"duration_ms":round((time.monotonic()-started)*1000)}, ensure_ascii=False), flush=True)

        CANONICAL_MATCHES_CACHE = canonical_matches
        CANONICAL_MATCHES_CACHE_AT = time.monotonic()
        return applied
    except Exception as exc:
        print(json.dumps({"event":"wbr_fixture_merge_stage_failed","stage":stage,
            "duration_ms":round((time.monotonic()-started)*1000),"error":str(exc)[:300]}, ensure_ascii=False), flush=True)
        raise RuntimeError(stage + ": " + str(exc)[:400]) from exc


def fetch_open_matchday(season="2627", offset=0, limit=15):
    """Import a bounded slice of Open-Matchday daily CSVs; supplemental, non-live data."""
    base = "https://raw.githubusercontent.com/oladeeayo/open-matchday/master"
    start = max(0, int(offset))
    count = min(max(int(limit), 1), 20)
    headers = {"User-Agent":"WorldBettingRadar/1.0", "Accept":"text/csv"}
    try:
        summary_payload, _ = fetch_json(base + "/build_summary.json", {"User-Agent":"WorldBettingRadar/1.0","Accept":"application/json"})
        leagues = summary_payload.get("leagues", []) if isinstance(summary_payload, dict) else []
        if not isinstance(leagues, list) or not leagues:
            raise ValueError("Open-Matchday build summary has no league list")
        selected = leagues[start:start + count]
        batches, reports = [], []
        total_results = total_fixtures = rejected = 0
        for league in selected:
            folder = str(league.get("folder", "")).strip("/")
            name = league.get("league") or folder.rsplit("/", 1)[-1]
            if not folder.startswith("data/") or ".." in folder.split("/"):
                reports.append({"provider":"Open-Matchday","league":name,"status":"INVALID_FOLDER"})
                continue
            normalized = []
            for kind in ("results", "fixtures"):
                csv_url = base + "/" + folder + "/" + kind + "_" + str(season) + ".csv"
                try:
                    request = urllib.request.Request(csv_url, headers=headers, method="GET")
                    with urllib.request.urlopen(request, timeout=12) as response:
                        csv_text = response.read(4 * 1024 * 1024 + 1).decode("utf-8-sig")
                    if len(csv_text.encode("utf-8")) > 4 * 1024 * 1024:
                        raise ValueError("CSV exceeds 4 MiB safety limit")
                    before_count = len(normalized)
                    for row in csv.DictReader(io.StringIO(csv_text)):
                        home = (row.get("home") or "").strip()
                        away = (row.get("away") or "").strip()
                        match_date = (row.get("date") or "").strip()
                        if not home or not away or not match_date:
                            rejected += 1
                            continue
                        kickoff = match_date
                        if (row.get("time") or "").strip():
                            kickoff += "T" + row["time"].strip() + ":00+01:00"
                        native_id = "|".join((match_date, home.casefold(), away.casefold()))
                        try:
                            home_score = int(row["ft_home"]) if row.get("ft_home") not in (None, "") else None
                        except (TypeError, ValueError):
                            home_score = None
                        try:
                            away_score = int(row["ft_away"]) if row.get("ft_away") not in (None, "") else None
                        except (TypeError, ValueError):
                            away_score = None
                        item = {
                            "provider":"Open-Matchday","source":"Open-Matchday","sport":"football",
                            "source_match_id":native_id,"provider_match_id":native_id,
                            "provider_match_key":"Open-Matchday:"+native_id,
                            "kickoff_utc":kickoff,"home_team_original":home,"away_team_original":away,
                            "competition_name":name,"status":"FINISHED" if kind == "results" else "SCHEDULED",
                            "home_score":home_score,"away_score":away_score,
                            "season":str(season),"gameweek":row.get("gw") or None,
                            "half_time_home":row.get("ht_home") or None,
                            "half_time_away":row.get("ht_away") or None,
                            "half_time_result":row.get("ht_result") or None,
                            "source_dataset":"open-matchday",
                            "stats_availability":{key:(row.get(key) or None) for key in (
                                "home_shots","away_shots","home_target","away_target",
                                "home_fouls","away_fouls","home_corners","away_corners",
                                "home_corners_1h","away_corners_1h","home_corners_2h","away_corners_2h",
                                "home_yellow","away_yellow","home_red","away_red","goal_minutes")},
                            "raw_provider_fields":row,
                            "retrieved_at_utc":datetime.now(timezone.utc).isoformat()
                        }
                        normalized.append(item)
                    kind_count = len(normalized) - before_count
                    if kind == "results": total_results += kind_count
                    else: total_fixtures += kind_count
                except urllib.error.HTTPError as exc:
                    if exc.code != 404:
                        reports.append({"provider":"Open-Matchday","league":name,"dataset":kind,"status":"HTTP_ERROR","http_status":exc.code})
                except Exception as exc:
                    reports.append({"provider":"Open-Matchday","league":name,"dataset":kind,"status":"ERROR","message":str(exc)[:180]})
            if normalized:
                batches.append({"provider":"Open-Matchday:"+str(name),"matches":normalized})
            reports.append({"provider":"Open-Matchday","league":name,"status":"OK" if normalized else "NO_ROWS","fixtures_and_results":len(normalized)})
        reports.insert(0, {
            "provider":"Open-Matchday","status":"OK" if batches else "NO_DATA",
            "season":str(season),"league_offset":start,"leagues_requested":len(selected),
            "leagues_total":len(leagues),"result_rows":total_results,"fixture_rows":total_fixtures,
            "rejected":rejected,"next_offset":start+len(selected) if start+len(selected)<len(leagues) else None,
            "note":"Daily CSV dataset, not live. Missing stats remain null. Personal/non-commercial research only; attribution and upstream terms apply."
        })
        return batches, reports
    except Exception as exc:
        return [], [{"provider":"Open-Matchday","status":"ERROR","message":str(exc)[:240]}]


def fetch_legacy_keyless_providers(target_date):
    """Restore the legacy WBR keyless SportScore feed parsing and OpenLigaDB fixtures."""
    batches, reports = [], []

    def first(obj, *keys):
        if not isinstance(obj, dict): return None
        for key in keys:
            value = obj.get(key)
            if value not in (None, ""): return value
        return None

    def team_name(value):
        if isinstance(value, str): return value.strip() or None
        if isinstance(value, dict):
            return first(value, "displayName", "display_name", "name", "team_name", "teamName", "shortName", "fullName")
        return None

    def sportscore_rows(payload):
        if isinstance(payload, list): return payload
        if not isinstance(payload, dict): return []
        for key in ("matches", "fixtures", "data", "results", "events"):
            value = payload.get(key)
            if isinstance(value, list): return value
            if isinstance(value, dict):
                for nested in ("matches", "fixtures", "items", "results", "events"):
                    if isinstance(value.get(nested), list): return value[nested]
        return []

    # TheSportsDB public test key 123: low-volume supplementary football fixtures.
    try:
        query = urlencode({"d": target_date, "s": "Soccer"})
        payload, _ = fetch_json("https://www.thesportsdb.com/api/v1/json/123/eventsday.php?" + query,
            {"Accept":"application/json","User-Agent":"WorldBettingRadar/1.0"})
        events = payload.get("events") or [] if isinstance(payload, dict) else []
        normalized, rejected = [], 0
        for event in events if isinstance(events, list) else []:
            if not isinstance(event, dict):
                rejected += 1
                continue
            kickoff = event.get("strTimestamp")
            if not kickoff and event.get("dateEvent"):
                kickoff = event["dateEvent"] + ("T" + event["strTime"] + "Z" if event.get("strTime") else "T12:00:00Z")
            home, away, native_id = event.get("strHomeTeam"), event.get("strAwayTeam"), event.get("idEvent")
            if not kickoff or not home or not away or not native_id:
                rejected += 1
                continue
            normalized.append({
                "provider":"TheSportsDB","source":"TheSportsDB","sport":"football",
                "source_match_id":str(native_id),"provider_match_id":str(native_id),
                "provider_match_key":"TheSportsDB:"+str(native_id),"kickoff_utc":str(kickoff),
                "home_team_original":str(home),"away_team_original":str(away),
                "competition_name":event.get("strLeague"),"status":event.get("strStatus"),
                "home_score":event.get("intHomeScore"),"away_score":event.get("intAwayScore"),
                "home_team_badge":event.get("strHomeTeamBadge"),"away_team_badge":event.get("strAwayTeamBadge"),
                "league_badge":event.get("strLeagueBadge"),"raw_provider_fields":event,
                "retrieved_at_utc":datetime.now(timezone.utc).isoformat()
            })
        batches.append({"provider":"TheSportsDB","matches":normalized})
        reports.append({"provider":"TheSportsDB","status":"OK" if normalized else "EMPTY",
            "fixtures":len(normalized),"received":len(events) if isinstance(events,list) else 0,
            "rejected":rejected,"query_date":target_date,
            "note":"Public v1 test key 123; low-volume supplementary fixtures/artwork only, not live odds or xG."})
    except urllib.error.HTTPError as exc:
        reports.append({"provider":"TheSportsDB","status":"HTTP_ERROR","http_status":exc.code})
    except Exception as exc:
        reports.append({"provider":"TheSportsDB","status":"ERROR","message":str(exc)[:200]})

    def fetch_sport(sport):
        provider = "SportScore:" + sport
        try:
            matches_url = "https://sportscore.com/api/widget/matches/?" + urlencode({"sport": sport, "limit": 50})
            fixtures_url = "https://sportscore.com/api/v1/fixtures/?" + urlencode({"sport": sport, "date": target_date, "status": "upcoming", "limit": 50})
            payload, headers = fetch_json(matches_url, {"Accept": "application/json", "User-Agent": "WorldBettingRadar/1.0"})
            upcoming_payload, upcoming_headers = fetch_json(fixtures_url, {"Accept": "application/json", "User-Agent": "WorldBettingRadar/1.0"})
            recent_rows, upcoming_rows = sportscore_rows(payload), sportscore_rows(upcoming_payload)
            normalized, seen, rejected = [], set(), 0
            for item in list(recent_rows) + list(upcoming_rows):
                if not isinstance(item, dict):
                    rejected += 1
                    continue
                home = team_name(first(item, "home_team", "home", "homeTeam", "home_name", "homeName", "team1"))
                away = team_name(first(item, "away_team", "away", "awayTeam", "away_name", "awayName", "team2"))
                kickoff = first(item, "kickoff_utc", "kickoff", "start_time", "match_date", "date", "datetime", "matchDateTimeUTC", "time", "start_at", "startTime")
                if isinstance(kickoff, dict):
                    kickoff = first(kickoff, "utc", "datetime", "date", "timestamp", "start")
                if not home or not away or not kickoff:
                    rejected += 1
                    continue
                native_id = first(item, "id", "match_id", "fixture_id", "event_id", "slug", "match_slug")
                key = str(native_id) if native_id is not None else "|".join((str(kickoff), home, away))
                if key in seen: continue
                seen.add(key)
                competition_obj = first(item, "competition", "league", "tournament")
                competition = first(item, "competition_name", "competitionName", "league_name", "leagueName")
                if isinstance(competition_obj, dict):
                    competition = competition or first(competition_obj, "name", "title", "slug")
                elif competition is None and isinstance(competition_obj, str):
                    competition = competition_obj
                score_home = first(item, "home_score", "home_goals", "homeScore", "score_home")
                score_away = first(item, "away_score", "away_goals", "awayScore", "score_away")
                normalized.append({
                    "provider":"SportScore", "source":"SportScore", "sport":sport,
                    "source_match_id":key, "provider_match_id":key,
                    "provider_match_key":"SportScore:" + sport + ":" + key,
                    "kickoff_utc":str(kickoff), "home_team_original":home, "away_team_original":away,
                    "competition_name":competition, "status":first(item, "status", "state"),
                    "home_score":score_home, "away_score":score_away,
                    "raw_provider_fields":item, "retrieved_at_utc":datetime.now(timezone.utc).isoformat()
                })
            batches.append({"provider":provider,"matches":normalized})
            reports.append({
                "provider":provider, "status":"OK" if normalized else "NO_NORMALIZABLE_FIXTURES",
                "fixtures":len(normalized), "recent_live_received":len(recent_rows),
                "upcoming_received":len(upcoming_rows), "rejected":rejected,
                "cache_control":headers.get("Cache-Control") or upcoming_headers.get("Cache-Control"),
                "query_date":target_date,
                "note":"Legacy keyless SportScore endpoints; recent/live plus date-scoped upcoming fixtures."
            })
        except urllib.error.HTTPError as exc:
            reports.append({"provider":provider,"status":"HTTP_ERROR","http_status":exc.code})
        except Exception as exc:
            reports.append({"provider":provider,"status":"ERROR","message":str(exc)[:240]})

    with ThreadPoolExecutor(max_workers=4, thread_name_prefix="wbr-sportscore") as pool:
        list(pool.map(fetch_sport, ("football", "basketball", "cricket", "tennis")))

    def fetch_openligadb_league(league):
        try:
            season = int(target_date[:4])
            payload, _ = fetch_json("https://api.openligadb.de/getmatchdata/"+league+"/"+str(season),
                {"Accept":"application/json","User-Agent":"WorldBettingRadar/1.0"})
            rows, rejected = [], 0
            for item in payload if isinstance(payload, list) else []:
                if not isinstance(item, dict):
                    rejected += 1
                    continue
                h, a = item.get("team1") or {}, item.get("team2") or {}
                home = (h.get("teamName") or h.get("name")) if isinstance(h, dict) else str(h)
                away = (a.get("teamName") or a.get("name")) if isinstance(a, dict) else str(a)
                kickoff = item.get("matchDateTimeUTC") or item.get("matchDateTime")
                if not home or not away or not kickoff:
                    rejected += 1
                    continue
                results = item.get("matchResults") or []
                final = next((x for x in reversed(results) if isinstance(x,dict) and x.get("resultTypeID") in (2,3,4)),{})
                mid = item.get("matchID") or item.get("matchId")
                rows.append({"provider":"OpenLigaDB","source":"OpenLigaDB","sport":"football",
                    "source_match_id":str(mid),"provider_match_id":str(mid),"provider_match_key":"OpenLigaDB:"+str(mid),
                    "kickoff_utc":str(kickoff),"home_team_original":str(home),"away_team_original":str(away),
                    "competition_name":item.get("leagueName") or league,"status":item.get("matchStatus"),
                    "home_score":final.get("pointsTeam1"),"away_score":final.get("pointsTeam2"),
                    "raw_provider_fields":item,"retrieved_at_utc":datetime.now(timezone.utc).isoformat()})
            batches.append({"provider":"OpenLigaDB:"+league,"matches":rows})
            reports.append({"provider":"OpenLigaDB:"+league,"status":"OK" if rows else "EMPTY","fixtures":len(rows),"rejected":rejected})
        except urllib.error.HTTPError as exc:
            reports.append({"provider":"OpenLigaDB:"+league,"status":"HTTP_ERROR","http_status":exc.code})
        except Exception as exc:
            reports.append({"provider":"OpenLigaDB:"+league,"status":"ERROR","message":str(exc)[:240]})
    with ThreadPoolExecutor(max_workers=3, thread_name_prefix="wbr-openligadb") as pool:
        list(pool.map(fetch_openligadb_league, ("bl1", "bl2", "bl3")))

    return batches, reports



def fetch_api_football_live(target_date):
    """Fetch both date-scoped fixtures and the dedicated live=all feed."""
    if not API_FOOTBALL_KEY:
        return None, {"provider":"API-Football","status":"MISSING_SERVER_SECRET"}
    headers = {"x-apisports-key":API_FOOTBALL_KEY,"x-rapidapi-key":API_FOOTBALL_KEY,
               "Accept":"application/json","User-Agent":"WBR-ApiFootball-Adapter/1.0"}
    rows_by_id = {}
    reports = []
    for label, params in (("schedule", {"date":target_date}), ("live", {"live":"all"})):
        try:
            payload, response_headers = fetch_json(
                "https://v3.football.api-sports.io/fixtures?" + urlencode(params), headers)
            items = payload.get("response", []) if isinstance(payload,dict) else []
            accepted = 0
            for item in items if isinstance(items,list) else []:
                if not isinstance(item,dict): continue
                fixture=item.get("fixture") or {}; teams=item.get("teams") or {}
                home=teams.get("home") or {}; away=teams.get("away") or {}
                league=item.get("league") or {}; goals=item.get("goals") or {}
                fid=fixture.get("id"); kickoff=fixture.get("date")
                if fid is None or not home.get("name") or not away.get("name") or not kickoff: continue
                row={"provider":"API-Football","source":"API-Football","sport":"football",
                    "source_match_id":str(fid),"provider_match_id":str(fid),
                    "provider_match_key":"API-Football:"+str(fid),"kickoff_utc":str(kickoff),
                    "home_team_original":str(home["name"]),"away_team_original":str(away["name"]),
                    "competition_name":league.get("name"),
                    "status":(fixture.get("status") or {}).get("short"),
                    "home_score":goals.get("home"),"away_score":goals.get("away"),
                    "is_live_feed":label=="live","raw_provider_fields":item,
                    "retrieved_at_utc":datetime.now(timezone.utc).isoformat()}
                if label=="live": row["is_live"]=True
                rows_by_id[str(fid)]=row
                accepted += 1
            reports.append({"feed":label,"status":"OK" if accepted else "EMPTY",
                            "fixtures":accepted,"http_status":200,
                            "remaining":response_headers.get("x-ratelimit-requests-remaining")})
        except urllib.error.HTTPError as exc:
            reports.append({"feed":label,"status":"HTTP_ERROR","http_status":exc.code})
        except Exception as exc:
            reports.append({"feed":label,"status":"ERROR","message":str(exc)[:200]})
    rows=list(rows_by_id.values())
    live_count=sum(1 for row in rows if row.get("is_live"))
    schedule_report=next((x for x in reports if x["feed"]=="schedule"),{})
    live_report=next((x for x in reports if x["feed"]=="live"),{})
    success=any(x["status"] in ("OK","EMPTY") for x in reports)
    overall="OK" if all(x["status"] in ("OK","EMPTY") for x in reports) else ("PARTIAL_ERROR" if success else "ERROR")
    return ({"provider":"API-Football","matches":rows} if success else None), {
        "provider":"API-Football","status":overall,"fixtures":len(rows),
        "scheduled_fixtures":schedule_report.get("fixtures",0),
        "live_fixtures":live_count,"feeds":reports,"query_date":target_date,
        "scope":"date schedule plus dedicated live=all endpoint"
    }


def fetch_football_data_org(target_date):
    """Fetch one date-scoped football-data.org v4 fixture request."""
    if not FOOTBALL_DATA_KEY:
        return None, {"provider":"football-data.org","status":"MISSING_SERVER_SECRET"}
    try:
        payload, headers = fetch_json(
            "https://api.football-data.org/v4/matches?" + urlencode({"dateFrom":target_date,"dateTo":target_date}),
            {"X-Auth-Token":FOOTBALL_DATA_KEY,"Accept":"application/json","User-Agent":"WorldBettingRadar/1.0"})
        items = payload.get("matches", []) if isinstance(payload,dict) else []
        rows = []
        for item in items if isinstance(items,list) else []:
            if not isinstance(item,dict): continue
            home=item.get("homeTeam") or {}; away=item.get("awayTeam") or {}
            competition=item.get("competition") or {}; score=item.get("score") or {}
            full=score.get("fullTime") or {}; half=score.get("halfTime") or {}
            mid=item.get("id"); kickoff=item.get("utcDate")
            if mid is None or not home.get("name") or not away.get("name") or not kickoff: continue
            rows.append({"provider":"football-data.org","source":"football-data.org",
                "sport":"football","source_match_id":str(mid),"provider_match_id":str(mid),
                "provider_match_key":"football-data.org:"+str(mid),"kickoff_utc":str(kickoff),
                "home_team_original":str(home["name"]),"away_team_original":str(away["name"]),
                "home_team_id":home.get("id"),"away_team_id":away.get("id"),
                "competition_name":competition.get("name"),"competition_id":competition.get("id"),
                "status":item.get("status"),"home_score":full.get("home"),"away_score":full.get("away"),
                "home_ht_score":half.get("home"),"away_ht_score":half.get("away"),
                "matchday":item.get("matchday"),"stage":item.get("stage"),
                "raw_provider_fields":item,"retrieved_at_utc":datetime.now(timezone.utc).isoformat()})
        return {"provider":"football-data.org","matches":rows}, {
            "provider":"football-data.org","status":"OK" if rows else "EMPTY",
            "fixtures":len(rows),"http_status":200,
            "requests_available":headers.get("X-RequestsAvailable"),
            "note":"Date-scoped subscribed-competition coverage; not a worldwide fixture catalogue."}
    except urllib.error.HTTPError as exc:
        return None, {"provider":"football-data.org","status":"HTTP_ERROR","http_status":exc.code}
    except Exception as exc:
        return None, {"provider":"football-data.org","status":"ERROR","message":str(exc)[:240]}



def fetch_api_ninjas_football(target_date):
    """Fetch league fixtures concurrently with bounded workers and per-request timeout."""
    if not API_NINJAS_KEY:
        return [], {"provider":"API Ninjas","status":"MISSING_SERVER_SECRET"}
    leagues = ("bundesliga", "austrianbundesliga", "epl", "laliga", "seriea", "ligue1", "ucl")

    def fetch_league(league):
        try:
            url = "https://api.api-ninjas.com/v1/soccermatches?" + urlencode({"league":league,"date":target_date})
            payload, _ = fetch_json(url, {"X-Api-Key":API_NINJAS_KEY,"Accept":"application/json","User-Agent":"WorldBettingRadar/1.0"})
            if not isinstance(payload,list):
                raise ValueError("Unexpected API Ninjas response shape")
            rows = []
            for item in payload:
                if not isinstance(item,dict): continue
                home=item.get("home_team") or {}; away=item.get("away_team") or {}
                kickoff=item.get("start_time"); game_id=item.get("game_id")
                if not kickoff or not game_id or not home.get("name") or not away.get("name"): continue
                rows.append({"provider":"API Ninjas","source":"API Ninjas","sport":"football",
                    "source_match_id":str(game_id),"provider_match_id":str(game_id),
                    "provider_match_key":"API-Ninjas:"+str(game_id),"kickoff_utc":str(kickoff),
                    "home_team_original":str(home["name"]),"away_team_original":str(away["name"]),
                    "home_team_id":home.get("team_id"),"away_team_id":away.get("team_id"),
                    "competition_name":league,"competition_id":league,"status":item.get("status"),
                    "home_score":item.get("home_score"),"away_score":item.get("away_score"),
                    "raw_provider_fields":item,"retrieved_at_utc":datetime.now(timezone.utc).isoformat()})
            return {"provider":"API Ninjas:"+league,"matches":rows}, {"league":league,"status":"OK" if rows else "EMPTY","fixtures":len(rows)}
        except urllib.error.HTTPError as exc:
            return None, {"league":league,"status":"HTTP_ERROR","http_status":exc.code}
        except Exception as exc:
            return None, {"league":league,"status":"ERROR","message":str(exc)[:180]}

    with ThreadPoolExecutor(max_workers=3, thread_name_prefix="wbr-ninjas") as pool:
        results = list(pool.map(fetch_league, leagues))
    batches = [batch for batch, _ in results if batch is not None]
    reports = [report for _, report in results]
    total = sum(report.get("fixtures",0) for report in reports)
    statuses=[report["status"] for report in reports]
    overall="OK" if any(x=="OK" for x in statuses) else ("EMPTY" if all(x=="EMPTY" for x in statuses) else "PARTIAL_ERROR")
    return batches, {"provider":"API Ninjas","status":overall,"fixtures":total,"leagues":reports}

def fetch_espn_day(target_date):
    """Fetch configured ESPN leagues concurrently; one slow league cannot serialize the full feed."""
    date_compact=target_date.replace("-", "")

    def fetch_league(league):
        url=f"https://site.api.espn.com/apis/site/v2/sports/soccer/{league}/scoreboard?dates={date_compact}"
        try:
            payload, _=fetch_json(url, {"Accept":"application/json", "User-Agent":"WBR/1.0"})
            normalized=normalize_espn_response(payload)
            return {"provider":f"ESPN:{league}","matches":normalized["matches"]}, {
                "provider":f"ESPN:{league}","status":"OK" if normalized["count"] else "EMPTY",
                "fixtures":normalized["count"],"rejected":len(normalized["rejected"]),"query_date":target_date}
        except urllib.error.HTTPError as exc:
            return None, {"provider":f"ESPN:{league}","status":"HTTP_ERROR","http_status":exc.code}
        except Exception as exc:
            return None, {"provider":f"ESPN:{league}","status":"ERROR","message":str(exc)[:250]}

    with ThreadPoolExecutor(max_workers=min(6,max(1,len(ESPN_LEAGUES))), thread_name_prefix="wbr-espn") as pool:
        results=list(pool.map(fetch_league, ESPN_LEAGUES))
    return [batch for batch,_ in results if batch is not None], [report for _,report in results]

# Supabase is the durable store for the Frankfurt deployment. Local files remain
# a development fallback only; when Supabase is configured, failures are raised
# rather than silently falling back to an empty ephemeral filesystem.
SUPABASE_URL = os.environ.get("SUPABASE_URL", "").strip().rstrip("/")
SUPABASE_SERVICE_ROLE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()
SUPABASE_TABLE = os.environ.get("WBR_SUPABASE_TABLE", "wbr_state").strip()

def supabase_enabled():
    if bool(SUPABASE_URL) != bool(SUPABASE_SERVICE_ROLE_KEY):
        raise RuntimeError("Both SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must be configured.")
    return bool(SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY)

def supabase_request(method, query="", payload=None, prefer=None):
    endpoint = SUPABASE_URL + "/rest/v1/" + SUPABASE_TABLE
    if query:
        endpoint += "?" + query
    headers = {
        "apikey": SUPABASE_SERVICE_ROLE_KEY,
        "Authorization": "Bearer " + SUPABASE_SERVICE_ROLE_KEY,
        "Accept": "application/json",
    }
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    if prefer:
        headers["Prefer"] = prefer
    request = urllib.request.Request(endpoint, data=data, headers=headers, method=method)
    retryable = {429, 500, 502, 503, 504}
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                raw = response.read()
                return json.loads(raw.decode("utf-8")) if raw else None
        except urllib.error.HTTPError as exc:
            detail = exc.read(1000).decode("utf-8", "replace")
            if exc.code in retryable and attempt < 2:
                time.sleep(0.5 * (2 ** attempt))
                continue
            raise RuntimeError("Supabase REST " + str(exc.code) + ": " + detail[:700]) from exc
        except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
            if attempt < 2:
                time.sleep(0.5 * (2 ** attempt))
                continue
            raise RuntimeError("Supabase connection failed: " + str(exc)[:400]) from exc

def read_json(name, default):
    if supabase_enabled():
        query = urlencode({"select": "id,payload", "id": "eq." + name})
        rows = supabase_request("GET", query=query) or []
        if not rows:
            return default
        root = rows[0].get("payload")
        # Accept both the legacy Frankfurt manifest (__wbr_chunked__/chunks)
        # and the newer kind=list manifest. Existing rows are never rewritten
        # merely by reading them.
        is_chunked = isinstance(root, dict) and (
            root.get("__wbr_chunked__") is True or root.get("kind") == "list"
        )
        if is_chunked:
            count = root.get("chunks", root.get("chunk_count", root.get("total_chunks")))
            chunk_prefix = str(root.get("chunk_prefix") or (name + "::chunk::"))
            chunk_query = urlencode({
                "select": "id,payload",
                "id": "like." + chunk_prefix + "%",
                "order": "id.asc",
            })
            chunk_rows = supabase_request("GET", query=chunk_query) or []
            if not isinstance(count, int) or count < 0:
                raise RuntimeError("Invalid Supabase chunk count for " + name)
            chunk_rows = chunk_rows[:count]
            if len(chunk_rows) != count:
                raise RuntimeError(
                    "Incomplete Supabase chunks for " + name +
                    ": expected " + str(count) + ", found " + str(len(chunk_rows))
                )
            expected_ids = [
                chunk_prefix + str(index).zfill(5)
                for index in range(count)
            ]
            actual_ids = [row.get("id") for row in chunk_rows]
            if actual_ids != expected_ids:
                raise RuntimeError("Supabase chunk sequence mismatch for " + name)
            result = []
            for row in chunk_rows:
                part = row.get("payload")
                if isinstance(part, list):
                    result.extend(part)
                else:
                    raise RuntimeError("Invalid Supabase chunk payload for " + name)
            return result
        return root if root is not None else default
    try:
        with (DATA / name).open("r", encoding="utf-8") as f: return json.load(f)
    except (OSError, ValueError):
        return default


def read_json_page(name, limit, offset):
    """Read only the Supabase chunks needed for one page; do not hydrate the full dataset."""
    if not supabase_enabled():
        records = read_json(name, [])
        if not isinstance(records, list):
            raise RuntimeError("Stored " + name + " payload is not an array")
        return records[offset:offset + limit], len(records)

    manifest_query = urlencode({"select":"id,payload","id":"eq." + name})
    rows = supabase_request("GET", query=manifest_query) or []
    if not rows:
        return [], 0
    root = rows[0].get("payload")
    is_chunked = isinstance(root, dict) and (
        root.get("__wbr_chunked__") is True or root.get("kind") == "list"
    )
    if not is_chunked:
        if not isinstance(root, list):
            raise RuntimeError("Stored " + name + " payload is not an array")
        return root[offset:offset + limit], len(root)

    count = root.get("chunks", root.get("chunk_count", root.get("total_chunks")))
    total = root.get("total_items")
    prefix = str(root.get("chunk_prefix") or (name + "::chunk::"))
    if not isinstance(count, int) or count < 0:
        raise RuntimeError("Invalid Supabase chunk count for " + name)
    if not isinstance(total, int) or total < 0:
        # Older manifests may omit total_items; preserve compatibility rather than guessing.
        records = read_json(name, [])
        if not isinstance(records, list):
            raise RuntimeError("Stored " + name + " payload is not an array")
        return records[offset:offset + limit], len(records)
    if count == 0 or offset >= total:
        return [], total

    chunk_size = (total + count - 1) // count
    first = offset // chunk_size
    last = min(count - 1, (offset + limit - 1) // chunk_size)
    expected_ids = [prefix + str(index).zfill(5) for index in range(first, last + 1)]
    chunk_query = urlencode({
        "select":"id,payload",
        "id":"in.(" + ",".join(expected_ids) + ")",
    })
    chunk_rows = supabase_request("GET", query=chunk_query) or []
    by_id = {row.get("id"): row.get("payload") for row in chunk_rows}
    missing = [chunk_id for chunk_id in expected_ids if chunk_id not in by_id]
    if missing:
        raise RuntimeError(
            "Incomplete Supabase page for " + name + ": missing " + str(len(missing)) + " chunk(s)"
        )

    records = []
    for chunk_id in expected_ids:
        part = by_id[chunk_id]
        if not isinstance(part, list):
            raise RuntimeError("Invalid Supabase chunk payload for " + name)
        records.extend(part)
    local_offset = offset - first * chunk_size
    return records[local_offset:local_offset + limit], total


def write_json(name, value):
    if supabase_enabled():
        if isinstance(value, list):
            # Immutable versioned chunks; commit by switching the manifest last.
            # This keeps the previous complete dataset readable if any chunk fails.
            chunk_size = 50
            chunk_prefix = name + "::chunk::" + uuid.uuid4().hex + "::"
            chunks = [value[i:i + chunk_size] for i in range(0, len(value), chunk_size)]
            indexed_chunks = list(enumerate(chunks))
            # Send a few chunk rows per PostgREST request. The old implementation
            # issued one HTTP request per 50 matches (160+ sequentially queued
            # requests for two 4k-match resources). Batches stay deliberately
            # small, while immutable chunk IDs and manifest-last publication
            # preserve the all-or-nothing reader contract.
            rows_per_request = 4
            request_batches = [
                indexed_chunks[i:i + rows_per_request]
                for i in range(0, len(indexed_chunks), rows_per_request)
            ]

            def write_chunk_batch(entries):
                records = [
                    {"id": chunk_prefix + str(index).zfill(5), "payload": chunk}
                    for index, chunk in entries
                ]
                supabase_request(
                    "POST", payload=records,
                    prefer="resolution=merge-duplicates,return=minimal",
                )

            if request_batches:
                with ThreadPoolExecutor(
                    max_workers=min(4, len(request_batches)),
                    thread_name_prefix="wbr-supabase-batch",
                ) as pool:
                    list(pool.map(write_chunk_batch, request_batches))

            root = {
                "__wbr_chunked__": True,
                "chunks": len(chunks),
                "kind": "array",
                "chunk_prefix": chunk_prefix,
                "total_items": len(value),
                "updated_at_utc": datetime.now(timezone.utc).isoformat(),
            }
            # Manifest-last commit point: readers see old or new complete version.
            supabase_request(
                "POST", payload=[{"id": name, "payload": root}],
                prefer="resolution=merge-duplicates,return=minimal",
            )
        else:
            supabase_request(
                "POST", payload=[{"id": name, "payload": value}],
                prefer="resolution=merge-duplicates,return=minimal",
            )
        return
    DATA.mkdir(parents=True, exist_ok=True)
    tmp = DATA / (name + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    tmp.replace(DATA / name)

def fetch_json(url, headers):
    req = urllib.request.Request(url, headers=headers, method="GET")
    with urllib.request.urlopen(req, timeout=8) as response:
        body = response.read()
        return json.loads(body.decode("utf-8")), dict(response.headers)

def load_provider_catalog():
    # provider_catalog.json is the checked-in source of truth in this deployment.
    # Older code looked for provider_registry.json, which is not shipped here.
    catalog_path = Path(__file__).parent / "provider_catalog.json"
    if not catalog_path.is_file():
        return {"schema_version":"1.0","providers":[]}
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    if not isinstance(catalog, dict) or not isinstance(catalog.get("providers"), list):
        raise RuntimeError("provider_catalog.json has an invalid schema")
    return catalog


def source_registry():
    items = []
    for p in load_provider_catalog().get("providers", []):
        if not isinstance(p, dict): continue
        name = p.get("name") or "Unknown"
        env = p.get("secret_env")
        configured = bool(os.environ.get(env, "")) if env else True
        adapter = p.get("integration_status", "not_tested")
        enabled = bool(p.get("enabled", False))
        if env and not configured:
            status = "MISSING_SERVER_SECRET"
        elif adapter in ("verified", "adapter_present_unverified") and enabled:
            status = "REGISTERED_ADAPTER"
        elif adapter in ("verified", "adapter_present_unverified"):
            status = "ADAPTER_AVAILABLE_DISABLED"
        else:
            status = str(adapter).upper()
        items.append({
            "name":name,"provider":name,"provider_name":name,
            "configured":configured,"secret_required":bool(env),
            "scope":p.get("scope","not_declared"),
            "integration_status":adapter,"adapter_status":adapter,
            "status":status,"enabled":enabled,
            "notes":p.get("notes"),"quota_remaining":p.get("quota_remaining"),
            "last_success":p.get("last_success"),"last_error":p.get("last_error")
        })
    return items


def provider_status():
    return {
        "providers":source_registry(),
        "sync_protected":bool(SYNC_TOKEN),
        "storage":"supabase_wbr_state" if supabase_enabled() else "local_ephemeral_filesystem",
        "note":"Registry status is not a live health check; only sync results confirm provider availability."
    }

def perform_sync(body):
    target_date = str(body.get("date") or date.today().isoformat())
    try:
        date.fromisoformat(target_date)
    except ValueError:
        raise ValueError("invalid_date")
    stamp=datetime.now(timezone.utc).isoformat()
    result={"date":target_date,"retrieved_at_utc":stamp,"providers":[]}
    batches=[]
    if body.get("sportapi", True):
        if not SPORTAPI_KEY:
            result["providers"].append({"provider":"SportAPI.ai","status":"MISSING_SERVER_SECRET"})
        else:
            try:
                payload,headers=fetch_json("https://sportapi.ai/api/fixtures/date/"+target_date,{"X-Api-Key":SPORTAPI_KEY,"Accept":"application/json"})
                fixtures=payload.get("data") if isinstance(payload,dict) else payload
                if fixtures is None and isinstance(payload,dict): fixtures=payload.get("fixtures",[])
                if not isinstance(fixtures,list): fixtures=[]
                normalized=[]
                for item in fixtures:
                    if isinstance(item,dict):
                        row=dict(item); row.setdefault("provider","SportAPI.ai"); row.setdefault("source","SportAPI.ai")
                        row.setdefault("retrieved_at_utc",stamp); row.setdefault("provider_match_id",row.get("id")); row.setdefault("provider_match_key",str(row.get("id")) if row.get("id") is not None else None)
                        normalized.append(row)
                batches.append({"provider":"SportAPI.ai","matches":normalized})
                result["providers"].append({"provider":"SportAPI.ai","status":"OK","fixtures":len(normalized),"rate_limit_remaining":headers.get("X-RateLimit-Remaining")})
            except urllib.error.HTTPError as e: result["providers"].append({"provider":"SportAPI.ai","status":"HTTP_ERROR","http_status":e.code,"message":e.read(500).decode("utf-8","replace")})
            except Exception as e: result["providers"].append({"provider":"SportAPI.ai","status":"ERROR","message":str(e)[:300]})
    # Open-Matchday is a supplemental historical/daily dataset, never a core live feed.
    # Historical CSV imports are deliberately opt-in; never block live fixture sync.
    if body.get("open_matchday", False):
        om_season = str(body.get("open_matchday_season") or os.environ.get("OPEN_MATCHDAY_SEASON", "2627"))
        try:
            om_offset = int(body.get("open_matchday_offset", 0))
            om_limit = int(body.get("open_matchday_limit", 10))
            om_batches, om_reports = fetch_open_matchday(om_season, om_offset, om_limit)
            batches.extend(om_batches)
            result["providers"].extend(om_reports)
        except (TypeError, ValueError) as exc:
            result["providers"].append({"provider":"Open-Matchday","status":"INVALID_OPTIONS","message":str(exc)[:160]})
    # Independent provider collectors run concurrently. A slow feed must not
    # serialize every other adapter; each HTTP request is separately bounded.
    with ThreadPoolExecutor(max_workers=5, thread_name_prefix="wbr-provider") as pool:
        futures = {}
        if body.get("api_ninjas", True):
            futures["api_ninjas"] = pool.submit(fetch_api_ninjas_football, target_date)
        if body.get("football_data_org", True):
            futures["football_data_org"] = pool.submit(fetch_football_data_org, target_date)
        if body.get("api_football", True):
            futures["api_football"] = pool.submit(fetch_api_football_live, target_date)
        if body.get("espn", True):
            futures["espn"] = pool.submit(fetch_espn_day, target_date)
        if body.get("sportscore", True) or body.get("openligadb", True):
            futures["legacy"] = pool.submit(fetch_legacy_keyless_providers, target_date)

        if "api_ninjas" in futures:
            ninjas_batches, ninjas_report = futures["api_ninjas"].result()
            batches.extend(ninjas_batches)
            result["providers"].append(ninjas_report)
        if "football_data_org" in futures:
            fd_batch, fd_report = futures["football_data_org"].result()
            if fd_batch is not None: batches.append(fd_batch)
            result["providers"].append(fd_report)
        if "api_football" in futures:
            api_fb_batch, api_fb_report = futures["api_football"].result()
            if api_fb_batch is not None: batches.append(api_fb_batch)
            result["providers"].append(api_fb_report)
        if "espn" in futures:
            espn_batches, espn_reports = futures["espn"].result()
            batches.extend(espn_batches)
            result["providers"].extend(espn_reports)
        if "legacy" in futures:
            legacy_batches, legacy_reports = futures["legacy"].result()
            if body.get("sportscore", True):
                batches.extend([b for b in legacy_batches if str(b.get("provider", "")).startswith("SportScore:")])
                result["providers"].extend([r for r in legacy_reports if str(r.get("provider", "")).startswith("SportScore:")])
            if body.get("openligadb", True):
                batches.extend([b for b in legacy_batches if str(b.get("provider", "")).startswith("OpenLigaDB:")])
                result["providers"].extend([r for r in legacy_reports if str(r.get("provider", "")).startswith("OpenLigaDB:")])
    if body.get("puntersedge", True):
        if not PUNTERSEDGE_KEY:
            result["providers"].append({"provider":"PuntersEdge","status":"MISSING_SERVER_SECRET"})
        else:
            try:
                payload,headers=fetch_json("https://api.puntersedge.online/v1/sports",{"X-API-Key":PUNTERSEDGE_KEY,"Accept":"application/json"})
                if not isinstance(payload,list): raise ValueError("Unexpected sports catalogue response")
                write_json("puntersedge_sports.json",{"retrieved_at_utc":stamp,"sports":payload})
                result["providers"].append({"provider":"PuntersEdge","status":"OK","sports_count":len(payload),"credits_remaining":headers.get("X-Credits-Remaining"),"credits_used":headers.get("X-Credits-Used"),"note":"Catalogue only; no odds markets requested."})
            except urllib.error.HTTPError as e: result["providers"].append({"provider":"PuntersEdge","status":"HTTP_ERROR","http_status":e.code,"message":e.read(500).decode("utf-8","replace")})
            except Exception as e: result["providers"].append({"provider":"PuntersEdge","status":"ERROR","message":str(e)[:300]})
    # Apply every successful fixture batch without replacing other providers' rows.
    if batches:
        try:
            applied=persist_fixture_batches(batches,stamp)
            result["fixture_merge"]={"provider_count":applied["provider_count"],"reports":applied["provider_reports"],"total_source_matches":len(applied["matches"]),"canonical_matches":applied["canonical_schedule"]["count"]}
        except Exception as e:
            result["fixture_merge"]={"status":"ERROR","message":str(e)[:300]}
    if body.get("moviodds", True):
        if not MOVIODDS_KEY:
            result["providers"].append({"provider":"MoviOdds","status":"MISSING_SERVER_SECRET"})
        else:
            try:
                payload,headers=fetch_json("https://moviodds.com/odds?sport=soccer",{"X-API-Key":MOVIODDS_KEY,"Accept":"application/json"})
                existing_matches=read_json("matches.json",[]); existing_odds=read_json("odds.json",[])
                processed=process_moviodds_payload(payload,existing_matches,existing_odds,retrieved_at_utc=stamp)
                write_json("moviodds_raw.json",processed["raw_archive"])
                write_json("odds.json",processed["odds"])
                write_json("matched_odds.json",processed["matched_odds"])
                write_json("moviodds_ingest_report.json",processed["ingest_report"])
                result["providers"].append({"provider":"MoviOdds","status":"OK_NORMALIZED","matched_quotes":processed["matched_odds"]["matched_count"],"unmatched_quotes":processed["matched_odds"]["unmatched_count"]})
            except urllib.error.HTTPError as e: result["providers"].append({"provider":"MoviOdds","status":"HTTP_ERROR","http_status":e.code,"message":e.read(500).decode("utf-8","replace")})
            except Exception as e: result["providers"].append({"provider":"MoviOdds","status":"ERROR","message":str(e)[:300]})
    odds=read_json("odds.json",[])
    radar=build_odds_radar(odds)
    write_json("odds_radar.json",radar)
    write_json("last_sync.json",result)
    # Safe operational diagnostics: never emit API keys, headers, or raw provider payloads.
    provider_summary = [
        {"provider": p.get("provider"), "status": p.get("status"),
         "fixtures": p.get("fixtures"), "http_status": p.get("http_status"),
         "message": str(p.get("message", ""))[:180] if p.get("status") in ("ERROR", "HTTP_ERROR", "PARTIAL_ERROR", "MISSING_SERVER_SECRET") else None}
        for p in result.get("providers", []) if isinstance(p, dict)
    ]
    print(json.dumps({"event":"wbr_sync_completed","date":target_date,
        "provider_summary":provider_summary,
        "fixture_merge":result.get("fixture_merge"),
        "timestamp_utc":stamp}, ensure_ascii=False, default=str), flush=True)
    return result

def execute_sync_job(job_id, body):
    global ACTIVE_SYNC_JOB_ID
    with SYNC_JOBS_LOCK:
        SYNC_JOBS[job_id]["status"] = "RUNNING"
        SYNC_JOBS[job_id]["started_at_utc"] = datetime.now(timezone.utc).isoformat()
    try:
        result = perform_sync(body)
        with SYNC_JOBS_LOCK:
            SYNC_JOBS[job_id].update({"status":"COMPLETED","result":result,"finished_at_utc":datetime.now(timezone.utc).isoformat()})
    except Exception as exc:
        with SYNC_JOBS_LOCK:
            SYNC_JOBS[job_id].update({"status":"FAILED","result":{"error":"sync_failed","message":str(exc)[:500]},"finished_at_utc":datetime.now(timezone.utc).isoformat()})
    finally:
        with SYNC_JOBS_LOCK:
            if ACTIVE_SYNC_JOB_ID == job_id:
                ACTIVE_SYNC_JOB_ID = None
            completed = [key for key, value in SYNC_JOBS.items() if value.get("status") in ("COMPLETED","FAILED")]
            for old_id in completed[:-MAX_SYNC_JOBS]:
                SYNC_JOBS.pop(old_id, None)


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, payload, head_only=False):
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", "0" if head_only else str(len(raw)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, HEAD, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-WBR-Sync-Token")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if not head_only:
            try:
                self.wfile.write(raw)
            except (BrokenPipeError, ConnectionResetError):
                pass

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, HEAD, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-WBR-Sync-Token")
        self.end_headers()

    def do_HEAD(self):
        path = urlparse(self.path).path.rstrip("/") or "/"
        health_payload = {
            "status": "ok",
            "service": "wbr-backend",
            "mode": "provider-ready",
            "data_dir_exists": DATA.exists(),
        }
        if path in ("/", "/health", "/api/v1/health"):
            return self._send(200, health_payload, head_only=True)
        return self._send(404, {"error": "not_found", "path": path}, head_only=True)

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"
        params = parse_qs(parsed.query)

        job_match = re.fullmatch(r"/api/v1/sync/jobs/([A-Za-z0-9_-]+)", path)
        if job_match:
            if not SYNC_TOKEN:
                return self._send(503, {"error":"sync_disabled"})
            if self.headers.get("X-WBR-Sync-Token","") != SYNC_TOKEN:
                return self._send(401, {"error":"unauthorized"})
            with SYNC_JOBS_LOCK:
                job = SYNC_JOBS.get(job_match.group(1))
                snapshot = dict(job) if job else None
            if snapshot is None:
                return self._send(404, {"error":"job_not_found","message":"Job is unknown or backend restarted."})
            return self._send(200, snapshot)

        # Read-only pagination over the complete durable arrays. The response
        # contract matches the Frankfurt frontend bridge and never truncates
        # the underlying Supabase records.
        if path in ("/api/v1/matches/page", "/api/v1/matches/canonical/page"):
            is_canonical = path == "/api/v1/matches/canonical/page"
            resource = "canonicalMatches" if is_canonical else "matches"
            filename = "canonical_matches.json" if is_canonical else "matches.json"
            try:
                limit = int((params.get("limit") or ["100"])[0])
                offset = int((params.get("offset") or ["0"])[0])
                if limit < 1 or offset < 0:
                    raise ValueError("limit must be positive and offset must be non-negative")
                limit = min(limit, 500)
                items, total = read_json_page(filename, limit, offset)
                return self._send(200, {
                    "resource": resource,
                    "items": items,
                    "total": total,
                    "limit": limit,
                    "offset": offset,
                    "has_more": offset + len(items) < total,
                })
            except Exception as e:
                return self._send(500, {"error":"pagination_failed","resource":resource,"message":str(e)[:250]})

        if path == "/api/v1/matches/canonical/by-date":
            try:
                target_date = (params.get("date") or [""])[0]
                date.fromisoformat(target_date)
                sport = (params.get("sport") or ["all"])[0].strip().casefold()
                status = (params.get("status") or ["all"])[0].strip().casefold()
                records = get_canonical_matches_cached()
                items = [
                    row for row in records
                    if isinstance(row, dict)
                    and str(row.get("kickoff_utc") or "")[:10] == target_date
                    and (sport == "all" or str(row.get("sport") or "").casefold() == sport)
                    and (status == "all" or str(row.get("status") or "").casefold() == status)
                ]
                return self._send(200, {
                    "resource": "canonicalMatchesByDate",
                    "date": target_date,
                    "items": items,
                    "total": len(items),
                })
            except ValueError:
                return self._send(400, {"error":"invalid_date","expected":"YYYY-MM-DD"})
            except Exception as e:
                return self._send(500, {"error":"canonical_date_query_failed","message":str(e)[:250]})

        if path in ("/api/v1/intelligence/sleeper", "/api/v1/intelligence/opendota"):
            filename = "sleeper_intelligence.json" if path.endswith("sleeper") else "opendota_intelligence.json"
            try:
                refresh = (params.get("refresh") or ["0"])[0] == "1"
                cached = read_json(filename, None)
                if cached is None or refresh:
                    cached = fetch_sleeper() if path.endswith("sleeper") else fetch_opendota()
                    write_json(filename, cached)
                return self._send(200, cached)
            except Exception as e:
                return self._send(502, {"error":"intelligence_fetch_failed","provider":"Sleeper" if path.endswith("sleeper") else "OpenDota","message":str(e)[:220]})
        if path == "/api/v1/weather/stadium":
            try:
                lat=(params.get("latitude") or [None])[0]
                lon=(params.get("longitude") or [None])[0]
                kickoff=(params.get("kickoff") or [None])[0]
                if lat is None or lon is None or not kickoff:
                    return self._send(400, {"error":"missing_parameters","required":["latitude","longitude","kickoff"]})
                return self._send(200, fetch_stadium_weather(lat,lon,kickoff,(params.get("timezone") or ["auto"])[0]))
            except Exception as e:
                return self._send(502, {"error":"weather_fetch_failed","message":str(e)[:220]})
        if path == "/api/v1/news/transfermarkt":
            try:
                country=(params.get("country") or ["at"])[0]
                limit=(params.get("limit") or ["30"])[0]
                payload=fetch_transfermarkt_news(country,limit)
                write_json("transfermarkt_news_"+country+".json",payload)
                return self._send(200,payload)
            except Exception as e:
                return self._send(502, {"error":"news_fetch_failed","message":str(e)[:220]})
        routes = {
            "/": lambda: {"status":"ok","service":"wbr-backend","mode":"provider-ready","data_dir_exists":DATA.exists()},
            "/health": lambda: {"status":"ok","service":"wbr-backend","mode":"provider-ready","data_dir_exists":DATA.exists()},
            "/api/v1/health": lambda: {"status":"ok","service":"wbr-backend","mode":"provider-ready","data_dir_exists":DATA.exists()},
            "/api/v1/sources": lambda: source_registry(),
            "/api/v1/matches": lambda: read_json("matches.json", []),
            "/api/v1/odds": lambda: read_json("odds.json", []),
            "/api/v1/forecasts": lambda: read_json("forecasts.json", []),
            "/api/v1/forecast-status": lambda: read_json("forecast_status.json", {
                "status": "NO_FORECAST_STATUS",
                "message": "No forecast run status has been stored by this backend yet.",
            }),
            "/api/v1/forecast-diagnostics": lambda: read_json("forecast_diagnostics.json", {
                "status": "NO_DIAGNOSTICS_RECORDED",
                "canonical_matches_count": len(read_json("canonical_matches.json", [])),
                "forecast_records_count": len(read_json("forecasts.json", [])),
                "message": "Diagnostics are not yet persisted by this backend; counts reflect the stored datasets.",
            }),
            "/api/v1/providers": lambda: provider_status(),
            "/api/v1/provider-status": lambda: provider_status(),
            "/api/v1/matches/canonical": lambda: read_json("canonical_matches.json", []),
            "/api/v1/odds/matched": lambda: read_json("matched_odds.json", {"odds":[],"matched_count":0,"unmatched_count":0,"status":"NO_IMPORTED_DATA"}),
            "/api/v1/odds/radar": lambda: read_json("odds_radar.json", {"markets":[],"quote_count":0,"status":"NO_IMPORTED_DATA"}),
            "/api/v1/sync/status": lambda: read_json("last_sync.json", {"status":"NO_SYNC_YET"}),
        }
        if path not in routes: return self._send(404, {"error":"not_found","path":path})
        return self._send(200, routes[path]())

    def do_POST(self):
        path = urlparse(self.path).path.rstrip("/")
        if path not in ("/api/v1/sync", "/api/v1/import/csv"):
            return self._send(404, {"error":"not_found","path":path})
        if not SYNC_TOKEN:
            return self._send(503, {"error":"sync_disabled","message":"Set WBR_SYNC_TOKEN in Render first."})
        if self.headers.get("X-WBR-Sync-Token","") != SYNC_TOKEN:
            return self._send(401, {"error":"unauthorized"})
        try:
            length = int(self.headers.get("Content-Length","0"))
            if length < 0 or length > MAX_IMPORT_BYTES:
                return self._send(413, {"error":"payload_too_large","max_bytes":MAX_IMPORT_BYTES})
            raw = self.rfile.read(length)
            if path == "/api/v1/import/csv":
                csv_text=raw.decode("utf-8-sig")
                qs=parse_qs(urlparse(self.path).query)
                provider=(qs.get("provider") or ["OpenFootball"])[0]
                season=(qs.get("season") or [None])[0]
                competition=(qs.get("competition") or [None])[0]
                normalized=normalize_csv(csv_text, provider=provider, season=season, competition=competition)
                batch={"provider":provider,"matches":normalized["matches"]}
                applied=persist_fixture_batches([batch], datetime.now(timezone.utc).isoformat())
                result={"provider":provider,"status":"IMPORTED","received":normalized["count"],"rejected":normalized["rejected"],"merge_report":applied["provider_reports"],"canonical_count":applied["canonical_schedule"]["count"]}
                write_json("last_csv_import.json",result)
                return self._send(200,result)
            body=json.loads(raw or b"{}")
        except UnicodeDecodeError:
            return self._send(400,{"error":"csv_must_be_utf8"})
        except Exception as e:
            return self._send(400,{"error":"invalid_request","message":str(e)[:200]})
        if not isinstance(body, dict):
            return self._send(400, {"error":"invalid_request","message":"JSON body must be an object"})
        target_date = str(body.get("date") or date.today().isoformat())
        try:
            date.fromisoformat(target_date)
        except ValueError:
            return self._send(400, {"error":"invalid_date"})

        global ACTIVE_SYNC_JOB_ID
        with SYNC_JOBS_LOCK:
            if ACTIVE_SYNC_JOB_ID and ACTIVE_SYNC_JOB_ID in SYNC_JOBS:
                active = SYNC_JOBS[ACTIVE_SYNC_JOB_ID]
                return self._send(202, {
                    "job_id":ACTIVE_SYNC_JOB_ID,
                    "status":active["status"],
                    "status_url":"/api/v1/sync/jobs/" + ACTIVE_SYNC_JOB_ID,
                    "message":"A WBR sync job is already active; returning its status.",
                    "deduplicated":True
                })
            job_id = uuid.uuid4().hex
            SYNC_JOBS[job_id] = {
                "job_id":job_id, "status":"QUEUED",
                "created_at_utc":datetime.now(timezone.utc).isoformat(),
                "started_at_utc":None, "finished_at_utc":None, "result":None
            }
            ACTIVE_SYNC_JOB_ID = job_id

        worker = threading.Thread(target=execute_sync_job, args=(job_id, body), daemon=True, name="wbr-sync-" + job_id[:8])
        worker.start()
        return self._send(202, {
            "job_id":job_id, "status":"QUEUED",
            "status_url":"/api/v1/sync/jobs/" + job_id,
            "message":"WBR sync accepted; provider collection and merge continue in background."
        })


    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)

if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", int(os.environ.get("PORT","10000"))), Handler).serve_forever()
