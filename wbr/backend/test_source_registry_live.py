import importlib.util
import http.client
import threading
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import sys
import tempfile
sys.path.insert(0, str(Path("wbr/backend").resolve()))

spec = importlib.util.spec_from_file_location("wbr_app", "wbr/backend/app.py")
app = importlib.util.module_from_spec(spec)
spec.loader.exec_module(app)

# The deployed source endpoint must use the catalog that is actually packaged.
sources = app.source_registry()
assert len(sources) >= 15, f"Expected the checked-in provider catalog, got {len(sources)}"
assert any(x["name"] == "OpenLigaDB" for x in sources)
assert any(x["name"] == "API-Football" for x in sources)
assert all(x.get("provider") and x.get("status") for x in sources)

# API-Football must query both today's schedule and the dedicated live feed.
app.API_FOOTBALL_KEY = "test-key"
calls = []
fixture = {
    "fixture":{"id":123,"date":"2026-12-08T19:00:00+00:00","status":{"short":"1H"}},
    "teams":{"home":{"name":"Home FC"},"away":{"name":"Away FC"}},
    "league":{"name":"Test League"},"goals":{"home":1,"away":0}
}
def fake_fetch_json(url, headers):
    calls.append(url)
    query = parse_qs(urlparse(url).query)
    if query.get("live") == ["all"]:
        return {"response":[fixture]}, {}
    if query.get("date") == ["2026-12-08"]:
        return {"response":[fixture]}, {}
    raise AssertionError("Unexpected API-Football query: " + url)
app.fetch_json = fake_fetch_json
batch, report = app.fetch_api_football_live("2026-12-08")
assert len(calls) == 2, f"Expected schedule + live requests, got {calls}"
assert batch is not None and len(batch["matches"]) == 1, "Duplicate fixture should be merged by provider ID"
assert batch["matches"][0].get("is_live") is True, "Live endpoint marker was not preserved"
assert report["live_fixtures"] == 1
assert report["scheduled_fixtures"] == 1
print("WBR source registry and API-Football live/schedule tests passed.")

# A normal live sync must not perform the slow historical Open-Matchday CSV import.
with tempfile.TemporaryDirectory() as tmp:
    app.DATA = Path(tmp)
    app.SUPABASE_URL = ""
    app.SUPABASE_SERVICE_ROLE_KEY = ""
    app.fetch_open_matchday = lambda *args, **kwargs: (_ for _ in ()).throw(
        AssertionError("Historical Open-Matchday import must be opt-in")
    )
    empty_sync = app.perform_sync({
        "sportapi":False, "api_ninjas":False, "football_data_org":False,
        "api_football":False, "espn":False, "sportscore":False,
        "openligadb":False, "puntersedge":False, "moviodds":False
    })
    assert not any(p.get("provider") == "Open-Matchday" for p in empty_sync["providers"])
print("WBR live sync skips historical Open-Matchday import by default.")

# Render/platform health probes must succeed for both GET and HEAD on the root.
server = app.ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
server_thread = threading.Thread(target=server.serve_forever, daemon=True)
server_thread.start()
try:
    connection = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=3)
    connection.request("GET", "/")
    root_get = connection.getresponse()
    root_body = root_get.read()
    assert root_get.status == 200, f"GET / expected 200, got {root_get.status}"
    assert b'"status": "ok"' in root_body, "GET / did not return the health payload"
    connection.request("HEAD", "/")
    root_head = connection.getresponse()
    assert root_head.status == 200, f"HEAD / expected 200, got {root_head.status}"
    assert root_head.read() == b"", "HEAD / must not return a response body"
    connection.close()
finally:
    server.shutdown()
    server.server_close()
    server_thread.join(timeout=3)
print("WBR root GET/HEAD health probe tests passed.")
