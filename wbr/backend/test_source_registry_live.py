import importlib.util
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import sys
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
