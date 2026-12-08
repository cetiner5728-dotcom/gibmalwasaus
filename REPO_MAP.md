This file is a merged representation of a subset of the codebase, containing files not matching ignore patterns, combined into a single document by Repomix.
The content has been processed where content has been compressed (code blocks are separated by ⋮---- delimiter).

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Files matching these patterns are excluded: **/node_modules/**, **/dist/**, **/build/**, **/.git/**, **/coverage/**, **/__pycache__/**, **/*.pyc, **/*.lock, **/*.map, **/*.zip, **/*.jpg, **/*.jpeg, **/*.png, **/*.webp, **/*.pdf, **/*.csv, **/*.parquet, **/*.sqlite, **/*.db, **/exports/**, **/data/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Content has been compressed - code blocks are separated by ⋮---- delimiter
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
.agents/
  skills/
    loading-speed-optimizer/
      SKILL.md
    memory-leak-performance/
      SKILL.md
    realtime-api-handler/
      SKILL.md
    supabase-sql-pro/
      SKILL.md
    superpowers-workflow/
      SKILL.md
    wrb-ui-design/
      SKILL.md
.github/
  workflows/
    update-repomap.yml
    wbr-backend-validation.yml
    wbr-tipsaudit.yml
tipsaudit/
  index.html
  TEAM_LOGOS_PLAN.md
tools/
  tipsaudit_collect.py
wbr/
  backend/
    app.py
    AUTO_SYNC_SETUP_DE.md
    data_schema.json
    IMPORTER_V1_16_INTEGRATION_DE.md
    provider_catalog.json
    README_DE.md
    README.md
    requirements.txt
    test_canonical.py
    test_odds_matching.py
    test_provider_sync.py
    test_source_registry_live.py
    WBR_BACKEND_INTEGRATION_PLAN.md
    wbr_keyless_intelligence.py
  apifootball.html
  index.html
  manifest.webmanifest
  providers.html
  puntersedge.html
  README.md
  sw.js
  wbr-icon.svg
WBR_FLOOT_PACKAGE/
  01_ARCHITECTURE.md
  02_DATA_CONTRACT.md
  04_FLOOT_BATCH_PLAN.md
  05_QA_ACCEPTANCE.md
  06_TEAM_LOGOS.md
  README.md
AGENTS.md
index.html
README.md
render.yaml
````

# Files

## File: .agents/skills/loading-speed-optimizer/SKILL.md
````markdown
# Loading Speed Optimizer

- Measure startup and route-level latency before optimizing.
- Render useful cached data immediately; refresh live data in the background.
- Parallelize independent startup requests and isolate optional failures with `Promise.allSettled`.
- Lazy-load heavy profiles, 3D scenes, and secondary tabs; preserve already-correct lazy boundaries.
- Set request timeouts, bounded cache TTL/size, and request deduplication.
- Prevent overlapping intervals and abort obsolete requests; do not reduce the underlying dataset to make the UI appear faster.
````

## File: .agents/skills/memory-leak-performance/SKILL.md
````markdown
# Memory Leak & Performance

- Bound in-memory caches by TTL and maximum entry count; evict expired/old entries.
- Deduplicate in-flight requests and prevent overlapping polling cycles.
- Clean up timers, event listeners, subscriptions, observers, and abort controllers on teardown.
- Dispose WebGL/Three.js geometries, materials, textures, renderers, and animation loops when views unmount.
- Avoid retaining full historical datasets in UI state when paging or virtualization is appropriate; do not hide or delete data.
- Profile before and after changes; prioritize Render memory and mobile-browser memory.
````

## File: .agents/skills/realtime-api-handler/SKILL.md
````markdown
# Realtime API Handler

- Use documented/free endpoints where possible; never claim an adapter is live without a successful test.
- Apply bounded timeouts (normally 4–5 seconds for optional upstreams), rate-limit protection, and retry backoff.
- Use `Promise.allSettled` for independent providers so one failure does not block the rest.
- Deduplicate in-flight calls and avoid duplicate polling across components.
- Validate response shape, normalize timestamps/identities, and record provider-specific errors.
- Never fabricate fixtures, odds, injuries, or bookmaker prices; never expose API keys.
````

## File: .agents/skills/supabase-sql-pro/SKILL.md
````markdown
# Supabase SQL Pro

- Inspect the live schema or checked-in migrations before writing SQL; use only verified tables and columns.
- Avoid `SELECT *` on large tables. Select required columns and page large reads.
- Filter and order on indexed columns; propose indexes only after checking existing indexes and query plans.
- Keep writes transactional and idempotent where possible. Preserve manifests, chunk ordering, and existing records.
- Never truncate, replace, or delete historical datasets as a performance shortcut.
- Respect PostgREST limits, request timeouts, and payload-size constraints; report unverified schema assumptions.
````

## File: .agents/skills/superpowers-workflow/SKILL.md
````markdown
# Superpowers Workflow

1. Reproduce the reported issue and identify the actual root cause before editing.
2. Read the repository map, relevant source, tests, imports, and existing helpers first.
3. Reuse existing architecture; do not duplicate services or invent provider capabilities.
4. Make the smallest cohesive change that solves the verified problem.
5. Preserve existing API contracts, historical data, and user-visible behavior unless explicitly requested.
6. Add or update focused tests; run the narrowest relevant tests and build/type checks.
7. Review the final diff for scope, regressions, secrets, and accidental generated files.
8. Group related work into one meaningful commit. Never claim a test or deployment ran without evidence.
````

## File: .agents/skills/wrb-ui-design/SKILL.md
````markdown
# WBR UI Design

- Keep the existing WBR visual language; do not redesign screens unless asked.
- Mobile-first layouts must remain responsive on Android/Samsung-sized screens.
- Prioritize readable match identity, kickoff, live status, model probability, odds provenance, and freshness.
- Show uncertainty and missing data honestly; distinguish unavailable, stale, and verified values.
- Market filters must respect match state and market availability (for example, halftime markets only when applicable).
- Avoid loading heavy profiles, charts, and 3D scenes before the user opens them.
````

## File: .github/workflows/update-repomap.yml
````yaml
name: Refresh REPO_MAP
on:
  push:
    branches: [wbr-deploy]
  workflow_dispatch:
permissions:
  contents: write
concurrency:
  group: repomap-${{ github.ref }}
  cancel-in-progress: true
jobs:
  repomap:
    if: github.actor != 'github-actions[bot]'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 1
      - name: Generate repository map snapshot
        uses: yamadashy/repomix/.github/actions/repomix@main
        with:
          output: REPO_MAP.md
          style: markdown
          compress: true
          ignore: "**/node_modules/**,**/dist/**,**/build/**,**/.git/**,**/coverage/**,**/__pycache__/**,**/*.pyc,**/*.lock,**/*.map,**/*.zip,**/*.jpg,**/*.jpeg,**/*.png,**/*.webp,**/*.pdf,**/*.csv,**/*.parquet,**/*.sqlite,**/*.db,**/exports/**,**/data/**"
      - name: Commit refreshed map
        uses: stefanzweifel/git-auto-commit-action@v5
        with:
          commit_message: "chore: refresh REPO_MAP"
          file_pattern: REPO_MAP.md
````

## File: .github/workflows/wbr-backend-validation.yml
````yaml
name: WBR backend sync validation

on:
  push:
    branches:
      - wbr-deploy
    paths:
      - "wbr/backend/**"
      - ".github/workflows/wbr-backend-validation.yml"
  pull_request:
    branches:
      - wbr-deploy
    paths:
      - "wbr/backend/**"
      - ".github/workflows/wbr-backend-validation.yml"
  workflow_dispatch:

jobs:
  validate-sync:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Compile backend
        run: python -m py_compile wbr/backend/app.py
      - name: Verify background sync contract and provider pipeline
        run: |
          python - <<'PY'
          import ast
          from pathlib import Path

          path = Path("wbr/backend/app.py")
          source = path.read_text(encoding="utf-8")
          tree = ast.parse(source)

          functions = {node.name: node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
          required = {"perform_sync", "execute_sync_job", "fetch_api_football_live"}
          missing = required - set(functions)
          assert not missing, f"Missing sync functions: {sorted(missing)}"
          assert [arg.arg for arg in functions["fetch_api_football_live"].args.args] == ["target_date"]

          for provider_path in (
              "fetch_open_matchday", "fetch_api_ninjas_football",
              "fetch_football_data_org", "fetch_api_football_live",
              "fetch_espn_day", "fetch_legacy_keyless_providers",
              "persist_fixture_batches", "process_moviodds_payload",
              "build_odds_radar",
          ):
              assert provider_path in source, f"Existing provider pipeline missing: {provider_path}"

          assert '"/api/v1/sync/jobs/' in source
          assert '"status":"QUEUED"' in source
          assert "threading.Thread" in source
          assert "BrokenPipeError" in source
          print("WBR async sync contract and provider pipeline checks passed.")
          PY

      - name: Test Supabase versioned chunk persistence
        run: |
          python - <<'PY'
          import importlib.util
          from pathlib import Path
          from urllib.parse import parse_qs
          import sys
          sys.path.insert(0, str(Path("wbr/backend").resolve()))

          spec = importlib.util.spec_from_file_location("wbr_app", "wbr/backend/app.py")
          app = importlib.util.module_from_spec(spec)
          spec.loader.exec_module(app)

          calls = []
          app.supabase_enabled = lambda: True
          def fake_supabase(method, query="", payload=None, prefer=None):
              calls.append((method, query, payload))
              return None
          app.supabase_request = fake_supabase

          original = [{"id": i} for i in range(121)]
          app.write_json("matches.json", original)
          writes = [item for item in calls if item[0] == "POST"]
          assert len(writes) == 4, f"Expected 3 chunk writes + manifest, got {len(writes)}"
          assert all(len(item[2]) == 1 for item in writes), "Chunk writes must be bounded to one row per request"
          manifest = writes[-1][2][0]["payload"]
          assert manifest["__wbr_chunked__"] is True
          assert manifest["chunks"] == 3
          assert manifest["total_items"] == 121
          assert all("chunk_prefix" in manifest for _ in [0])

          prefix = manifest["chunk_prefix"]
          rows = [
              {"id": prefix + "00000", "payload": original[:50]},
              {"id": prefix + "00001", "payload": original[50:100]},
              {"id": prefix + "00002", "payload": original[100:]},
          ]
          def fake_read(method, query="", payload=None, prefer=None):
              params = parse_qs(query)
              if params.get("id") == ["eq.matches.json"]:
                  return [{"id":"matches.json","payload":manifest}]
              if params.get("id", [""])[0].startswith("like."):
                  return rows
              raise AssertionError("Unexpected Supabase read query: " + query)
          app.supabase_request = fake_read
          restored = app.read_json("matches.json", [])
          assert restored == original, "Chunked dataset round-trip failed"
          print("Supabase versioned chunk write/read round-trip passed.")
          PY

      - name: Test provider registry and live fixtures
        run: python wbr/backend/test_source_registry_live.py
````

## File: .github/workflows/wbr-tipsaudit.yml
````yaml
name: WBR TipsAudit scheduled collector
on:
  schedule:
    - cron: "17 */6 * * *"
  workflow_dispatch:
permissions:
  contents: write
concurrency:
  group: wbr-tipsaudit-collector
  cancel-in-progress: false
jobs:
  collect:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.x"
      - name: Collect TipsAudit snapshot
        run: python tools/tipsaudit_collect.py
      - name: Commit snapshot
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
          git add tipsaudit/data/
          git commit -m "Archive TipsAudit snapshot" || echo "No changes to commit"
          git push
````

## File: tipsaudit/index.html
````html
<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#101722"><title>WBR · TipsAudit Collector</title>
<style>
:root{color-scheme:dark;font-family:system-ui,Arial,sans-serif;background:#101722;color:#edf2f7}*{box-sizing:border-box}body{margin:0;padding:16px;max-width:900px;margin:auto}header{padding:12px 2px 18px}h1{font-size:1.35rem;margin:0 0 6px}.muted{color:#a9b7c8;font-size:.88rem}.panel{background:#182433;border:1px solid #304257;border-radius:14px;padding:14px;margin:12px 0}.btn{display:block;width:100%;background:#2674bd;color:#fff;border:0;border-radius:10px;padding:14px;margin:8px 0;font-weight:700;font-size:1rem}.btn.alt{background:#405166}.stats{display:grid;grid-template-columns:repeat(2,1fr);gap:8px}.stat{background:#101a27;border-radius:10px;padding:12px}.num{font-size:1.5rem;font-weight:800}table{border-collapse:collapse;width:100%;font-size:.83rem}th,td{text-align:left;padding:9px 7px;border-bottom:1px solid #304257;white-space:nowrap}th{color:#b7c9dc}.scroll{overflow:auto}a{color:#8fc5ff}.ok{color:#70d6a0}.warn{color:#ffd27d}code{overflow-wrap:anywhere}
</style></head><body>
<header><h1>WORLDWIDE BETTING RADAR</h1><div class="muted">TipsAudit Collector · Mobile · ohne Floot · Data: TipsAudit</div></header>
<section class="panel"><b>Datensammlung</b><p class="muted">Lade Prognosen und Buchmachermargen direkt von der öffentlichen TipsAudit-API. Jeder erfolgreiche Abruf wird mit Zeitstempel auf diesem Handy gespeichert.</p><button class="btn" id="get">JETZT ABRUFEN & ARCHIVIEREN</button><button class="btn alt" id="json">Archiv als JSON sichern</button><button class="btn alt" id="csv">Aktuelle Prognosen als CSV</button><div class="muted" id="status">Bereit. Tippe auf „Jetzt abrufen“.</div></section>
<div class="stats"><div class="stat"><div class="muted">Prognosen</div><div class="num" id="n">–</div></div><div class="stat"><div class="muted">Actionable</div><div class="num" id="a">–</div></div><div class="stat"><div class="muted">Monitor</div><div class="num" id="m">–</div></div><div class="stat"><div class="muted">Gespeicherte Abrufe</div><div class="num" id="s">0</div></div></div>
<section class="panel"><b>Value-Signale (1X2)</b><p class="muted">Nur Einträge, die TipsAudit als Value-Signal markiert.</p><div class="scroll"><table><thead><tr><th>Spiel</th><th>Start UTC</th><th>Pick</th><th>Fair</th><th>Beste Quote</th><th>Buchmacher</th></tr></thead><tbody id="tips"><tr><td colspan="6">Noch keine Daten geladen.</td></tr></tbody></table></div></section>
<section class="panel"><b>Buchmacher-Margen · 30 Tage</b><div class="scroll"><table><thead><tr><th>Buchmacher</th><th>Marge</th><th>Spiele</th></tr></thead><tbody id="margins"><tr><td colspan="3">Noch keine Daten geladen.</td></tr></tbody></table></div></section>
<section class="panel"><b>Archiv & Grenzen</b><p class="muted">Das Archiv liegt im lokalen Speicher dieses Browserprofils. Exportiere es regelmäßig als JSON. Diese Seite sammelt nicht im Hintergrund und fragt nicht automatisch ab, wenn Chrome geschlossen ist. TipsAudit liefert hier Fußball-1X2-Prognosen und Margen, keinen vollständigen Liveticker.</p><p><a href="https://tipsaudit.com/api" target="_blank" rel="noopener">API-Dokumentation</a> · <a href="https://tipsaudit.com" target="_blank" rel="noopener">TipsAudit</a></p><button class="btn alt" id="clear">Lokales Archiv löschen</button><div class="muted">API: /api/v1/predictions · /api/v1/margins</div></section>
<script>
const P='https://tipsaudit.com/api/v1/predictions',M='https://tipsaudit.com/api/v1/margins',K='wbr_tipsaudit_archive_v1';let pred=null,marg=null;
const $=x=>document.getElementById(x),read=()=>{try{return JSON.parse(localStorage.getItem(K)||'[]')}catch{return[]}},esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function draw(){if(!pred)return;let ps=pred.predictions||[];$('n').textContent=pred.count??ps.length;$('a').textContent=pred.counts_by_status?.actionable??ps.filter(x=>x.status==='actionable').length;$('m').textContent=pred.counts_by_status?.monitor??ps.filter(x=>x.status==='monitor').length;$('s').textContent=read().length;
let vs=ps.filter(x=>x.value);$('tips').innerHTML=vs.length?vs.slice(0,100).map(x=>'<tr><td>'+esc(x.home)+' – '+esc(x.away)+'</td><td>'+esc(x.kickoff_utc)+'</td><td>'+esc(x.value.selection)+'</td><td>'+Number(x.value.fair_odds||0).toFixed(2)+'</td><td>'+Number(x.value.best_soft_odds||0).toFixed(2)+'</td><td>'+esc(x.value.bookmaker)+'</td></tr>').join(''):'<tr><td colspan="6">Keine Value-Signale im aktuellen Datensatz.</td></tr>';
let ms=marg?.margins||marg?.bookmakers||[];$('margins').innerHTML=ms.length?ms.map(x=>'<tr><td>'+esc(x.bookmaker||x.name)+'</td><td>'+Number(x.margin??x.average_margin??x.margin_pct??0).toFixed(2)+'%</td><td>'+esc(x.matches??x.sample_size??'–')+'</td></tr>').join(''):'<tr><td colspan="3">Keine Margenliste im Antwortformat erkannt. Rohdaten bleiben im Archiv erhalten.</td></tr>'}
async function get(){let b=$('get');b.disabled=true;$('status').textContent='Verbinde mit TipsAudit …';try{let [rp,rm]=await Promise.all([fetch(P,{cache:'no-store'}),fetch(M,{cache:'no-store'})]);if(!rp.ok||!rm.ok)throw Error('HTTP '+rp.status+' / '+rm.status);pred=await rp.json();marg=await rm.json();let snap={retrieved_at:new Date().toISOString(),predictions:pred,margins:marg};let ar=read();ar.push(snap);localStorage.setItem(K,JSON.stringify(ar));draw();$('status').innerHTML='<span class="ok">Erfolgreich gespeichert:</span> '+esc(snap.retrieved_at)}catch(e){$('status').innerHTML='<span class="warn">Abruf fehlgeschlagen:</span> '+esc(e.message)+'. Möglich: API nicht erreichbar oder Browser blockiert Cross-Origin-Zugriff (CORS).'}finally{b.disabled=false}}
function dl(n,t,type){let u=URL.createObjectURL(new Blob([t],{type})),a=document.createElement('a');a.href=u;a.download=n;a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)}
$('get').onclick=get;$('s').textContent=read().length;$('json').onclick=()=>dl('WBR_TipsAudit_Archiv.json',JSON.stringify(read(),null,2),'application/json');
$('csv').onclick=()=>{if(!pred)return alert('Zuerst Daten abrufen.');let rows=[['retrieved_at','id','league','home','away','kickoff_utc','status','fair_home','fair_draw','fair_away','value_selection','fair_odds','best_soft_odds','bookmaker'],...(pred.predictions||[]).map(x=>[pred.generated_at,x.id,x.league,x.home,x.away,x.kickoff_utc,x.status,x.fair_probabilities?.home,x.fair_probabilities?.draw,x.fair_probabilities?.away,x.value?.selection,x.value?.fair_odds,x.value?.best_soft_odds,x.value?.bookmaker])];dl('WBR_TipsAudit_Predictions.csv',rows.map(r=>r.map(v=>'"'+String(v??'').replace(/"/g,'""')+'"').join(',')).join('\n'),'text/csv')};
$('clear').onclick=()=>{if(confirm('Alle lokal gespeicherten TipsAudit-Snapshots löschen?')){localStorage.removeItem(K);$('s').textContent='0';$('status').textContent='Archiv gelöscht.'}};
</script></body></html>
````

## File: tipsaudit/TEAM_LOGOS_PLAN.md
````markdown
# WBR Team Logos – Integration Plan

## Zielbild
Teamwappen wie in professionellen Live-Score-Apps neben Heim- und Auswärtsteam, in Spielkarten, Tabellen, Teamprofilen und Matchdetails anzeigen.

## Verlässliche Zuordnung
- Primärschlüssel ist eine stabile Provider-Team-ID, nicht der sichtbare Teamname.
- Für jeden WBR-Teamdatensatz speichern: provider, provider_team_id, team_name_canonical, logo_url, logo_source, logo_checked_at, logo_rights_note.
- Provider-IDs bleiben getrennt (API-Football-ID ist nicht gleich football-data.org-ID).
- Namen-Aliase dienen nur zum Finden möglicher Matches; mehrdeutige Namen niemals automatisch zuordnen.
- Fehlende Wappen zeigen einen neutralen Initialen-Kreis, niemals ein falsches Logo.

## Bereits vorhandene Kandidaten
1. API-Football / API-Sports: Teams-Endpunkt liefert Team-ID und Logo; dokumentierte Medien-URL https://media.api-sports.io/football/teams/{team_id}.png. Die Dokumentation empfiehlt Logos zu speichern/cachen; Logos sind nicht Teil des normalen Tageskontingents, unterliegen aber Rate-Limits. Drittanbieterrechte bleiben zu beachten.
2. football-data.org: Teamobjekt enthält crest als Bild-URL. Gut als zweite Zuordnungsquelle für abgedeckte Wettbewerbe.
3. TipsAudit: Predictions-Endpunkt ist für 1X2-Fair-Odds nützlich; aus dem aktuell geprüften Payload allein ergibt sich keine belastbare Team-ID-/Logo-Zuordnung. Daher nicht als Logoquelle verwenden.

## Darstellung
- Kleine runde/contain Logos (ca. 28–36 px) neben Teamnamen.
- Auf Matchkarten beide Logos links/rechts vom Spielpaar; Tabellen kompakt.
- object-fit: contain, neutraler Hintergrund, Fallback bei HTTP-Fehlern.
- Logos niemals verzerren, umfärben oder als eigenes WBR-Branding ausgeben.

## Rechte und Caching
Provider-Logo-URLs sind keine automatische kommerzielle Lizenz. Vor öffentlicher/kommerzieller Veröffentlichung Nutzungsbedingungen und Rechte der jeweiligen Clubs/Ligen prüfen. Nur für Identifikation im Kontext der jeweiligen Begegnung verwenden. Keine Sammlung/Weiterveräußerung als Logo-Datenbank.

## Implementierungsreihenfolge
1. API-Football Team-IDs aus bereits geladenen Fixtures/Teams übernehmen (keine zusätzlichen teuren Polling-Aufrufe).
2. football-data.org crest als ergänzende Quelle für dessen eigene Team-IDs nutzen.
3. Team-Alias-/ID-Mapping einmalig pflegen und mehrdeutige Zuordnungen manuell prüfen.
4. Logo-URLs im WBR-Teamstamm cachen und auf Live-, Upcoming-, Result- und Standings-Karten anzeigen.
5. Metriken: Anteil der Teams mit validem Logo, fehlende Bilder, fehlerhafte Zuordnungen.

## Wichtiger aktueller Stand
TipsAudit Collector enthält derzeit keine Teamlogos. Logos gehören in den eigentlichen WBR-Match-/Team-Datenlayer; eine Zuordnung allein anhand von TipsAudit-Teamnamen wäre nicht zuverlässig.
````

## File: tools/tipsaudit_collect.py
````python
BASE = pathlib.Path("tipsaudit/data")
now = datetime.datetime.now(datetime.timezone.utc)
stamp = now.strftime("%Y%m%dT%H%M%SZ")
urls = {
snapshot = {"retrieved_at_utc": now.isoformat(), "source": "TipsAudit", "endpoints": {}}
⋮----
req = urllib.request.Request(url, headers={"User-Agent": "WBR-TipsAudit-Collector/1.0", "Accept": "application/json"})
⋮----
path = BASE / f"{stamp}.json"
payload = json.dumps(snapshot, ensure_ascii=False, separators=(",", ":")) + "\n"
⋮----
files = sorted(p.name for p in BASE.glob("20*.json") if p.name != "latest.json")
index = {"source": "TipsAudit", "updated_at_utc": now.isoformat(), "snapshots": files}
````

## File: wbr/backend/app.py
````python
#!/usr/bin/env python3
"""WBR backend bridge with server-side provider sync. No synthetic data."""
⋮----
# Load the small runtime bundle uploaded beside app.py. Only known backend
# module paths are extracted; no archive paths can escape this directory.
_BACKEND_DIR = Path(__file__).resolve().parent
_MODULE_BUNDLE = _BACKEND_DIR / "wbr_backend_modules.zip"
⋮----
_target = Path(_name)
⋮----
_dest = _BACKEND_DIR / _target
⋮----
# Indexed canonical resolver: patch the module used by the provider-batch
# coordinator (wbr_canonical), not the separate schedule materializer.
⋮----
crosswalk = crosswalk or {}
groups = []
unresolved = []
groups_by_id = {}
groups_by_key = {}
_match_key = _canonical_module._match_key
_utc = _canonical_module._utc
_detect_conflicts = _canonical_module.detect_conflicts
⋮----
provider_key = record.get("provider_match_key")
⋮----
match_id = crosswalk[provider_key]
target = groups_by_id.get(match_id)
⋮----
target = {"wbr_match_id": match_id, "provider_records": []}
⋮----
was_empty = not target["provider_records"]
⋮----
key = _match_key(record, tolerance_minutes, competition_registry)
⋮----
found = None
# The identity key contains sport, season, competition and both teams.
# Only inspect candidates in that exact bucket, not every existing group.
⋮----
first = group["provider_records"][0]
first_time = _utc(first.get("kickoff_utc"))
record_time = _utc(record.get("kickoff_utc"))
⋮----
found = group
⋮----
match_id = "wbr_" + _sha256(
found = {"wbr_match_id": match_id, "provider_records": []}
⋮----
records_in_group = group["provider_records"]
⋮----
# The coordinator may have imported resolve_matches directly before this
# patch. Replace any such alias too, so the optimized resolver is actually used.
_patched_aliases = []
⋮----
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
⋮----
SYNC_JOBS = {}
SYNC_JOBS_LOCK = threading.RLock()
ACTIVE_SYNC_JOB_ID = None
MAX_SYNC_JOBS = 100
CANONICAL_MATCHES_CACHE = None
CANONICAL_MATCHES_CACHE_AT = 0.0
CANONICAL_MATCHES_CACHE_LOCK = threading.Lock()
⋮----
def get_canonical_matches_cached()
⋮----
now = time.monotonic()
⋮----
records = read_json("canonical_matches.json", [])
⋮----
CANONICAL_MATCHES_CACHE = records
CANONICAL_MATCHES_CACHE_AT = now
⋮----
def rebuild_canonical(matches)
⋮----
def persist_fixture_batches(batches, stamp)
⋮----
started = time.monotonic()
stage = "read_existing_matches"
⋮----
existing = read_json("matches.json", [])
⋮----
stage = "apply_provider_batches"
applied = apply_provider_batches(existing, batches)
matches = applied["matches"]
canonical = applied["canonical_schedule"]
canonical_matches = canonical.get("matches", [])
⋮----
# Keep the full match corpus in its dedicated chunked resources. The
# canonical schedule report is metadata/diagnostics only: embedding the
# complete 4k+ match array a second time in one JSONB row makes Supabase
# time out while parsing/upserting the oversized payload.
canonical_report = dict(canonical) if isinstance(canonical, dict) else {}
⋮----
stage = "write:" + name
count = len(value) if isinstance(value, list) else None
⋮----
CANONICAL_MATCHES_CACHE = canonical_matches
CANONICAL_MATCHES_CACHE_AT = time.monotonic()
⋮----
def fetch_open_matchday(season="2627", offset=0, limit=15)
⋮----
"""Import a bounded slice of Open-Matchday daily CSVs; supplemental, non-live data."""
base = "https://raw.githubusercontent.com/oladeeayo/open-matchday/master"
start = max(0, int(offset))
count = min(max(int(limit), 1), 20)
headers = {"User-Agent":"WorldBettingRadar/1.0", "Accept":"text/csv"}
⋮----
leagues = summary_payload.get("leagues", []) if isinstance(summary_payload, dict) else []
⋮----
selected = leagues[start:start + count]
⋮----
total_results = total_fixtures = rejected = 0
⋮----
folder = str(league.get("folder", "")).strip("/")
name = league.get("league") or folder.rsplit("/", 1)[-1]
⋮----
normalized = []
⋮----
csv_url = base + "/" + folder + "/" + kind + "_" + str(season) + ".csv"
⋮----
request = urllib.request.Request(csv_url, headers=headers, method="GET")
⋮----
csv_text = response.read(4 * 1024 * 1024 + 1).decode("utf-8-sig")
⋮----
before_count = len(normalized)
⋮----
home = (row.get("home") or "").strip()
away = (row.get("away") or "").strip()
match_date = (row.get("date") or "").strip()
⋮----
kickoff = match_date
⋮----
native_id = "|".join((match_date, home.casefold(), away.casefold()))
⋮----
home_score = int(row["ft_home"]) if row.get("ft_home") not in (None, "") else None
⋮----
home_score = None
⋮----
away_score = int(row["ft_away"]) if row.get("ft_away") not in (None, "") else None
⋮----
away_score = None
item = {
⋮----
kind_count = len(normalized) - before_count
⋮----
def fetch_legacy_keyless_providers(target_date)
⋮----
"""Restore the legacy WBR keyless SportScore feed parsing and OpenLigaDB fixtures."""
⋮----
def first(obj, *keys)
⋮----
value = obj.get(key)
⋮----
def team_name(value)
⋮----
def sportscore_rows(payload)
⋮----
value = payload.get(key)
⋮----
# TheSportsDB public test key 123: low-volume supplementary football fixtures.
⋮----
query = urlencode({"d": target_date, "s": "Soccer"})
⋮----
events = payload.get("events") or [] if isinstance(payload, dict) else []
⋮----
kickoff = event.get("strTimestamp")
⋮----
kickoff = event["dateEvent"] + ("T" + event["strTime"] + "Z" if event.get("strTime") else "T12:00:00Z")
⋮----
def fetch_sport(sport)
⋮----
provider = "SportScore:" + sport
⋮----
matches_url = "https://sportscore.com/api/widget/matches/?" + urlencode({"sport": sport, "limit": 50})
fixtures_url = "https://sportscore.com/api/v1/fixtures/?" + urlencode({"sport": sport, "date": target_date, "status": "upcoming", "limit": 50})
⋮----
home = team_name(first(item, "home_team", "home", "homeTeam", "home_name", "homeName", "team1"))
away = team_name(first(item, "away_team", "away", "awayTeam", "away_name", "awayName", "team2"))
kickoff = first(item, "kickoff_utc", "kickoff", "start_time", "match_date", "date", "datetime", "matchDateTimeUTC", "time", "start_at", "startTime")
⋮----
kickoff = first(kickoff, "utc", "datetime", "date", "timestamp", "start")
⋮----
native_id = first(item, "id", "match_id", "fixture_id", "event_id", "slug", "match_slug")
key = str(native_id) if native_id is not None else "|".join((str(kickoff), home, away))
⋮----
competition_obj = first(item, "competition", "league", "tournament")
competition = first(item, "competition_name", "competitionName", "league_name", "leagueName")
⋮----
competition = competition or first(competition_obj, "name", "title", "slug")
⋮----
competition = competition_obj
score_home = first(item, "home_score", "home_goals", "homeScore", "score_home")
score_away = first(item, "away_score", "away_goals", "awayScore", "score_away")
⋮----
def fetch_openligadb_league(league)
⋮----
season = int(target_date[:4])
⋮----
home = (h.get("teamName") or h.get("name")) if isinstance(h, dict) else str(h)
away = (a.get("teamName") or a.get("name")) if isinstance(a, dict) else str(a)
kickoff = item.get("matchDateTimeUTC") or item.get("matchDateTime")
⋮----
results = item.get("matchResults") or []
final = next((x for x in reversed(results) if isinstance(x,dict) and x.get("resultTypeID") in (2,3,4)),{})
mid = item.get("matchID") or item.get("matchId")
⋮----
def fetch_api_football_live(target_date)
⋮----
"""Fetch both date-scoped fixtures and the dedicated live=all feed."""
⋮----
headers = {"x-apisports-key":API_FOOTBALL_KEY,"x-rapidapi-key":API_FOOTBALL_KEY,
rows_by_id = {}
reports = []
⋮----
items = payload.get("response", []) if isinstance(payload,dict) else []
accepted = 0
⋮----
fixture=item.get("fixture") or {}; teams=item.get("teams") or {}
home=teams.get("home") or {}; away=teams.get("away") or {}
league=item.get("league") or {}; goals=item.get("goals") or {}
fid=fixture.get("id"); kickoff=fixture.get("date")
⋮----
row={"provider":"API-Football","source":"API-Football","sport":"football",
⋮----
rows=list(rows_by_id.values())
live_count=sum(1 for row in rows if row.get("is_live"))
schedule_report=next((x for x in reports if x["feed"]=="schedule"),{})
live_report=next((x for x in reports if x["feed"]=="live"),{})
success=any(x["status"] in ("OK","EMPTY") for x in reports)
overall="OK" if all(x["status"] in ("OK","EMPTY") for x in reports) else ("PARTIAL_ERROR" if success else "ERROR")
⋮----
def fetch_football_data_org(target_date)
⋮----
"""Fetch one date-scoped football-data.org v4 fixture request."""
⋮----
items = payload.get("matches", []) if isinstance(payload,dict) else []
rows = []
⋮----
home=item.get("homeTeam") or {}; away=item.get("awayTeam") or {}
competition=item.get("competition") or {}; score=item.get("score") or {}
full=score.get("fullTime") or {}; half=score.get("halfTime") or {}
mid=item.get("id"); kickoff=item.get("utcDate")
⋮----
def fetch_api_ninjas_football(target_date)
⋮----
"""Fetch league fixtures concurrently with bounded workers and per-request timeout."""
⋮----
leagues = ("bundesliga", "austrianbundesliga", "epl", "laliga", "seriea", "ligue1", "ucl")
⋮----
def fetch_league(league)
⋮----
url = "https://api.api-ninjas.com/v1/soccermatches?" + urlencode({"league":league,"date":target_date})
⋮----
home=item.get("home_team") or {}; away=item.get("away_team") or {}
kickoff=item.get("start_time"); game_id=item.get("game_id")
⋮----
results = list(pool.map(fetch_league, leagues))
batches = [batch for batch, _ in results if batch is not None]
reports = [report for _, report in results]
total = sum(report.get("fixtures",0) for report in reports)
statuses=[report["status"] for report in reports]
overall="OK" if any(x=="OK" for x in statuses) else ("EMPTY" if all(x=="EMPTY" for x in statuses) else "PARTIAL_ERROR")
⋮----
def fetch_espn_day(target_date)
⋮----
"""Fetch configured ESPN leagues concurrently; one slow league cannot serialize the full feed."""
date_compact=target_date.replace("-", "")
⋮----
url=f"https://site.api.espn.com/apis/site/v2/sports/soccer/{league}/scoreboard?dates={date_compact}"
⋮----
normalized=normalize_espn_response(payload)
⋮----
results=list(pool.map(fetch_league, ESPN_LEAGUES))
⋮----
# Supabase is the durable store for the Frankfurt deployment. Local files remain
# a development fallback only; when Supabase is configured, failures are raised
# rather than silently falling back to an empty ephemeral filesystem.
SUPABASE_URL = os.environ.get("SUPABASE_URL", "").strip().rstrip("/")
SUPABASE_SERVICE_ROLE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "").strip()
SUPABASE_TABLE = os.environ.get("WBR_SUPABASE_TABLE", "wbr_state").strip()
⋮----
def supabase_enabled()
⋮----
def supabase_request(method, query="", payload=None, prefer=None)
⋮----
endpoint = SUPABASE_URL + "/rest/v1/" + SUPABASE_TABLE
⋮----
headers = {
data = None
⋮----
data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
⋮----
request = urllib.request.Request(endpoint, data=data, headers=headers, method=method)
retryable = {429, 500, 502, 503, 504}
⋮----
raw = response.read()
⋮----
detail = exc.read(1000).decode("utf-8", "replace")
⋮----
def read_json(name, default)
⋮----
query = urlencode({"select": "id,payload", "id": "eq." + name})
rows = supabase_request("GET", query=query) or []
⋮----
root = rows[0].get("payload")
# Accept both the legacy Frankfurt manifest (__wbr_chunked__/chunks)
# and the newer kind=list manifest. Existing rows are never rewritten
# merely by reading them.
is_chunked = isinstance(root, dict) and (
⋮----
count = root.get("chunks", root.get("chunk_count", root.get("total_chunks")))
chunk_prefix = str(root.get("chunk_prefix") or (name + "::chunk::"))
chunk_query = urlencode({
chunk_rows = supabase_request("GET", query=chunk_query) or []
⋮----
chunk_rows = chunk_rows[:count]
⋮----
expected_ids = [
actual_ids = [row.get("id") for row in chunk_rows]
⋮----
result = []
⋮----
part = row.get("payload")
⋮----
def read_json_page(name, limit, offset)
⋮----
"""Read only the Supabase chunks needed for one page; do not hydrate the full dataset."""
⋮----
records = read_json(name, [])
⋮----
manifest_query = urlencode({"select":"id,payload","id":"eq." + name})
rows = supabase_request("GET", query=manifest_query) or []
⋮----
total = root.get("total_items")
prefix = str(root.get("chunk_prefix") or (name + "::chunk::"))
⋮----
# Older manifests may omit total_items; preserve compatibility rather than guessing.
⋮----
chunk_size = (total + count - 1) // count
first = offset // chunk_size
last = min(count - 1, (offset + limit - 1) // chunk_size)
expected_ids = [prefix + str(index).zfill(5) for index in range(first, last + 1)]
⋮----
by_id = {row.get("id"): row.get("payload") for row in chunk_rows}
missing = [chunk_id for chunk_id in expected_ids if chunk_id not in by_id]
⋮----
records = []
⋮----
part = by_id[chunk_id]
⋮----
local_offset = offset - first * chunk_size
⋮----
def write_json(name, value)
⋮----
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
⋮----
def write_chunk_batch(entries)
⋮----
records = [
⋮----
root = {
# Manifest-last commit point: readers see old or new complete version.
⋮----
tmp = DATA / (name + ".tmp")
⋮----
def fetch_json(url, headers)
⋮----
req = urllib.request.Request(url, headers=headers, method="GET")
⋮----
body = response.read()
⋮----
def load_provider_catalog()
⋮----
# provider_catalog.json is the checked-in source of truth in this deployment.
# Older code looked for provider_registry.json, which is not shipped here.
catalog_path = Path(__file__).parent / "provider_catalog.json"
⋮----
catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
⋮----
def source_registry()
⋮----
items = []
⋮----
name = p.get("name") or "Unknown"
env = p.get("secret_env")
configured = bool(os.environ.get(env, "")) if env else True
adapter = p.get("integration_status", "not_tested")
enabled = bool(p.get("enabled", False))
⋮----
status = "MISSING_SERVER_SECRET"
⋮----
status = "REGISTERED_ADAPTER"
⋮----
status = "ADAPTER_AVAILABLE_DISABLED"
⋮----
status = str(adapter).upper()
⋮----
def provider_status()
⋮----
def perform_sync(body)
⋮----
target_date = str(body.get("date") or date.today().isoformat())
⋮----
stamp=datetime.now(timezone.utc).isoformat()
result={"date":target_date,"retrieved_at_utc":stamp,"providers":[]}
batches=[]
⋮----
fixtures=payload.get("data") if isinstance(payload,dict) else payload
if fixtures is None and isinstance(payload,dict): fixtures=payload.get("fixtures",[])
if not isinstance(fixtures,list): fixtures=[]
normalized=[]
⋮----
row=dict(item); row.setdefault("provider","SportAPI.ai"); row.setdefault("source","SportAPI.ai")
⋮----
# Open-Matchday is a supplemental historical/daily dataset, never a core live feed.
# Historical CSV imports are deliberately opt-in; never block live fixture sync.
⋮----
om_season = str(body.get("open_matchday_season") or os.environ.get("OPEN_MATCHDAY_SEASON", "2627"))
⋮----
om_offset = int(body.get("open_matchday_offset", 0))
om_limit = int(body.get("open_matchday_limit", 10))
⋮----
# Independent provider collectors run concurrently. A slow feed must not
# serialize every other adapter; each HTTP request is separately bounded.
⋮----
futures = {}
⋮----
# Apply every successful fixture batch without replacing other providers' rows.
⋮----
applied=persist_fixture_batches(batches,stamp)
⋮----
existing_matches=read_json("matches.json",[]); existing_odds=read_json("odds.json",[])
processed=process_moviodds_payload(payload,existing_matches,existing_odds,retrieved_at_utc=stamp)
⋮----
odds=read_json("odds.json",[])
radar=build_odds_radar(odds)
⋮----
# Safe operational diagnostics: never emit API keys, headers, or raw provider payloads.
provider_summary = [
⋮----
def execute_sync_job(job_id, body)
⋮----
result = perform_sync(body)
⋮----
completed = [key for key, value in SYNC_JOBS.items() if value.get("status") in ("COMPLETED","FAILED")]
⋮----
class Handler(BaseHTTPRequestHandler)
⋮----
def _send(self, status, payload, head_only=False)
⋮----
raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
⋮----
def do_OPTIONS(self)
⋮----
def do_HEAD(self)
⋮----
path = urlparse(self.path).path.rstrip("/") or "/"
health_payload = {
⋮----
def do_GET(self)
⋮----
parsed = urlparse(self.path)
path = parsed.path.rstrip("/") or "/"
params = parse_qs(parsed.query)
⋮----
job_match = re.fullmatch(r"/api/v1/sync/jobs/([A-Za-z0-9_-]+)", path)
⋮----
job = SYNC_JOBS.get(job_match.group(1))
snapshot = dict(job) if job else None
⋮----
# Read-only pagination over the complete durable arrays. The response
# contract matches the Frankfurt frontend bridge and never truncates
# the underlying Supabase records.
⋮----
is_canonical = path == "/api/v1/matches/canonical/page"
resource = "canonicalMatches" if is_canonical else "matches"
filename = "canonical_matches.json" if is_canonical else "matches.json"
⋮----
limit = int((params.get("limit") or ["100"])[0])
offset = int((params.get("offset") or ["0"])[0])
⋮----
limit = min(limit, 500)
⋮----
target_date = (params.get("date") or [""])[0]
⋮----
sport = (params.get("sport") or ["all"])[0].strip().casefold()
status = (params.get("status") or ["all"])[0].strip().casefold()
records = get_canonical_matches_cached()
items = [
⋮----
filename = "sleeper_intelligence.json" if path.endswith("sleeper") else "opendota_intelligence.json"
⋮----
refresh = (params.get("refresh") or ["0"])[0] == "1"
cached = read_json(filename, None)
⋮----
cached = fetch_sleeper() if path.endswith("sleeper") else fetch_opendota()
⋮----
lat=(params.get("latitude") or [None])[0]
lon=(params.get("longitude") or [None])[0]
kickoff=(params.get("kickoff") or [None])[0]
⋮----
country=(params.get("country") or ["at"])[0]
limit=(params.get("limit") or ["30"])[0]
payload=fetch_transfermarkt_news(country,limit)
⋮----
routes = {
⋮----
def do_POST(self)
⋮----
path = urlparse(self.path).path.rstrip("/")
⋮----
length = int(self.headers.get("Content-Length","0"))
⋮----
raw = self.rfile.read(length)
⋮----
csv_text=raw.decode("utf-8-sig")
qs=parse_qs(urlparse(self.path).query)
provider=(qs.get("provider") or ["OpenFootball"])[0]
season=(qs.get("season") or [None])[0]
competition=(qs.get("competition") or [None])[0]
normalized=normalize_csv(csv_text, provider=provider, season=season, competition=competition)
batch={"provider":provider,"matches":normalized["matches"]}
applied=persist_fixture_batches([batch], datetime.now(timezone.utc).isoformat())
result={"provider":provider,"status":"IMPORTED","received":normalized["count"],"rejected":normalized["rejected"],"merge_report":applied["provider_reports"],"canonical_count":applied["canonical_schedule"]["count"]}
⋮----
body=json.loads(raw or b"{}")
⋮----
active = SYNC_JOBS[ACTIVE_SYNC_JOB_ID]
⋮----
job_id = uuid.uuid4().hex
⋮----
ACTIVE_SYNC_JOB_ID = job_id
⋮----
worker = threading.Thread(target=execute_sync_job, args=(job_id, body), daemon=True, name="wbr-sync-" + job_id[:8])
⋮----
def log_message(self, fmt, *args)
````

## File: wbr/backend/AUTO_SYNC_SETUP_DE.md
````markdown

````

## File: wbr/backend/data_schema.json
````json

````

## File: wbr/backend/IMPORTER_V1_16_INTEGRATION_DE.md
````markdown

````

## File: wbr/backend/provider_catalog.json
````json
{
  "schema_version": "1.0",
  "generated_for": "WBR 2026-27",
  "note": "Registry only. Never expose credentials or claim integrations are live based on this list.",
  "providers": [
    {
      "name": "GOAL API",
      "secret_env": "GOAL_API_KEY",
      "scope": "fixtures_live_odds",
      "integration_status": "adapter_pending",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "API-Football",
      "secret_env": "APIFOOTBALL_API_KEY",
      "scope": "fixtures_live_stats",
      "integration_status": "adapter_present_unverified",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "API-Football v3 adapter added for status, date fixtures and live fixtures; server-side key required and not yet verified."
    },
    {
      "name": "SportAPI.ai",
      "secret_env": "SPORTAPI_API_KEY",
      "scope": "fixtures",
      "integration_status": "adapter_present_unverified",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "MoviOdds",
      "secret_env": "MOVIODDS_API_KEY",
      "scope": "odds",
      "integration_status": "verified",
      "enabled": true,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "Server-side MOVIODDS_API_KEY configured and live REST endpoint tested successfully on 2026-11-25. Returns bet365-only pre-match/in-play odds; use documented per-sport market group IDs, polled_at, suspended and group_status. No bookmaker comparison; verify current bet365 price before betting. Free-plan limits apply."
    },
    {
      "name": "SportScore",
      "secret_env": null,
      "scope": "fixtures_live_scores_standings_h2h_player_stats",
      "integration_status": "adapter_present_unverified",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "Documented public REST adapter for live/recent fixtures across football, basketball, cricket and tennis. No API key required for attribution tier; visible dofollow SportScore attribution required. Direct WBR live endpoint added; not yet verified against deployed backend."
    },
    {
      "name": "football-data.org",
      "secret_env": "FOOTBALL_DATA_ORG_API_KEY",
      "scope": "fixtures_scores",
      "integration_status": "adapter_pending",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "OpenLigaDB",
      "secret_env": null,
      "scope": "fixtures_scores",
      "integration_status": "adapter_present_unverified",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "Public REST adapter added: available leagues by season and normalized match data by league shortcut/season. No API key required. Default season 2026 (2026/27); respect 60 requests/minute/IP and poll last-change endpoint."
    },
    {
      "name": "Open-Matchday",
      "secret_env": null,
      "scope": "football_2026_27_csv_results_fixtures_goals",
      "integration_status": "adapter_present_unverified",
      "enabled": true,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "Importer implemented. 75 competitions, daily CSV snapshot. Non-commercial informational/personal use only; attribution required; provider rights remain separate. Never use as live feed."
    },
    {
      "name": "Football-Data.co.uk",
      "secret_env": null,
      "scope": "research_csv_odds",
      "integration_status": "importer_pending",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "Football Charts API",
      "secret_env": "FOOTBALL_CHARTS_API_KEY",
      "scope": "research_stats",
      "integration_status": "adapter_pending",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "PropLine",
      "secret_env": "PROPLINE_API_KEY",
      "scope": "candidate",
      "integration_status": "verify_docs",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "OddsPapi",
      "secret_env": "ODDSPAPI_API_KEY",
      "scope": "candidate",
      "integration_status": "verify_docs",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "The Odds API",
      "secret_env": "THE_ODDS_API_KEY",
      "scope": "odds",
      "integration_status": "adapter_pending",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "PinnWire",
      "secret_env": "PINNWIRE_API_KEY",
      "scope": "candidate",
      "integration_status": "verify_docs",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "PinnRadar",
      "secret_env": "PINNRADAR_API_KEY",
      "scope": "candidate",
      "integration_status": "verify_docs",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "OpenFoot API",
      "secret_env": "OPENFOOT_API_KEY",
      "scope": "candidate",
      "integration_status": "verify_docs",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "KickoffAPI",
      "secret_env": "KICKOFF_API_KEY",
      "scope": "candidate",
      "integration_status": "verify_docs",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "Sportmonks",
      "secret_env": "SPORTMONKS_API_TOKEN",
      "scope": "fixtures_stats",
      "integration_status": "adapter_pending",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "ASA",
      "secret_env": "ASA_API_KEY",
      "scope": "candidate",
      "integration_status": "verify_docs",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "Open-Matchday local importer",
      "secret_env": null,
      "scope": "importer",
      "integration_status": "adapter_pending",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "SportScore alternative",
      "secret_env": null,
      "scope": "candidate",
      "integration_status": "verify_docs",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null
    },
    {
      "name": "PuntersEdge",
      "secret_env": "PUNTERSEDGE_API_KEY",
      "scope": "sports_prematch_odds_best_prices_sports_catalogue_au_racing",
      "integration_status": "adapter_present_catalogue_test_only",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "Sports odds are pre-match only; not an in-play feed. Sports catalogue sync implemented; odds sync must be explicitly selected per sport/market to control credits."
    },
    {
      "name": "SportsEvents24",
      "secret_env": null,
      "scope": "multi_sport_fixtures_results_tournaments",
      "integration_status": "adapter_present_unverified",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "Public no-key open-beta fixtures/results/tournaments API. Country+sport or tournament scope only; 100 requests/day, 10/minute, 5,000 returned rows/month, 100 rows/page. WBR adapter added; validate deployed endpoint before relying on it."
    },
    {
      "name": "ESPN",
      "secret_env": null,
      "scope": "experimental_scoreboard_football_basketball_nhl_nfl_mlb",
      "integration_status": "adapter_present_unverified",
      "enabled": true,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "Experimental public undocumented ESPN site scoreboard endpoint. Importer implemented for whitelisted leagues. No odds. Endpoint/schema may change; verify ESPN terms before commercial reuse."
    },
    {
      "name": "OpenFootball",
      "secret_env": null,
      "scope": "football_fixtures_results_2026_27",
      "integration_status": "verified",
      "enabled": true,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "No-key JSON importer implemented for 2026/27 and 2026. CC0-1.0 dataset. Fixtures/results only; no live scores, odds, lineups or injuries."
    },
    {
      "name": "Sporting Events",
      "secret_env": null,
      "scope": "multi_sport_fixtures_context",
      "integration_status": "adapter_present_unverified",
      "enabled": false,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "No-key CSV/JSON datasets, free personal and commercial use with attribution. Importer implemented for whitelisted datasets; fixture/context only, not live scores or odds."
    },
    {
      "name": "Fixture Download",
      "secret_env": null,
      "scope": "external_fixtures_reference",
      "integration_status": "website_reference_only",
      "enabled": true,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "External manual reference only. Terms prohibit redistribution, republishing, third-party use, and storage in another website or electronic retrieval system without written permission. No WBR automated import."
    },
    {
      "name": "LivePlayScore",
      "secret_env": null,
      "scope": "external_live_scoreboard_reference",
      "integration_status": "website_reference_only",
      "enabled": true,
      "quota_remaining": null,
      "last_success": null,
      "last_error": null,
      "notes": "Website linked as a manual live-score reference. No documented public API/export or redistribution permission confirmed; WBR does not scrape or ingest its scores."
    }
  ]
}
````

## File: wbr/backend/README_DE.md
````markdown

````

## File: wbr/backend/README.md
````markdown
# WBR backend deployment bridge

This is a minimal, read-only HTTP bridge for Render. It intentionally returns empty arrays when no imported data files exist. It does not fabricate fixtures, scores, odds, forecasts, or provider status.

## Routes
- GET /health
- GET /api/v1/health
- GET /api/v1/sources
- GET /api/v1/matches
- GET /api/v1/odds
- GET /api/v1/forecasts
- GET /api/v1/providers
- GET /api/v1/matches/canonical
- GET /api/v1/odds/matched

Place validated JSON snapshots in the data/ directory. Provider credentials must be configured as server-side environment variables only. This bridge does not yet call external providers; connect and test the provider adapters before calling it a live-data service.
````

## File: wbr/backend/requirements.txt
````
# No third-party dependencies; Python standard library only.
````

## File: wbr/backend/test_canonical.py
````python

````

## File: wbr/backend/test_odds_matching.py
````python

````

## File: wbr/backend/test_provider_sync.py
````python

````

## File: wbr/backend/test_source_registry_live.py
````python
spec = importlib.util.spec_from_file_location("wbr_app", "wbr/backend/app.py")
app = importlib.util.module_from_spec(spec)
⋮----
# The deployed source endpoint must use the catalog that is actually packaged.
sources = app.source_registry()
⋮----
# API-Football must query both today's schedule and the dedicated live feed.
⋮----
calls = []
fixture = {
def fake_fetch_json(url, headers)
⋮----
query = parse_qs(urlparse(url).query)
⋮----
# A normal live sync must not perform the slow historical Open-Matchday CSV import.
⋮----
empty_sync = app.perform_sync({
⋮----
# Render/platform health probes must succeed for both GET and HEAD on the root.
server = app.ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
server_thread = threading.Thread(target=server.serve_forever, daemon=True)
⋮----
connection = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=3)
⋮----
root_get = connection.getresponse()
root_body = root_get.read()
⋮----
root_head = connection.getresponse()
````

## File: wbr/backend/WBR_BACKEND_INTEGRATION_PLAN.md
````markdown

````

## File: wbr/backend/wbr_keyless_intelligence.py
````python
"""Keyless non-fixture intelligence connectors for WBR.
These datasets are stored separately from canonical match fixtures.
"""
⋮----
UA = "WorldBettingRadar/1.0"
⋮----
def _get_json(url, timeout=30)
⋮----
req = urllib.request.Request(url, headers={"Accept":"application/json", "User-Agent":UA})
⋮----
raw = response.read(12 * 1024 * 1024 + 1)
⋮----
def _get_text(url, timeout=20)
⋮----
req = urllib.request.Request(url, headers={"Accept":"application/rss+xml, application/xml, text/xml", "User-Agent":UA})
⋮----
raw = response.read(2 * 1024 * 1024 + 1)
⋮----
def fetch_sleeper()
⋮----
result = {"provider":"Sleeper", "retrieved_at_utc":datetime.now(timezone.utc).isoformat(), "sports":{}}
reports = []
⋮----
def fetch_opendota()
⋮----
result = {"provider":"OpenDota", "retrieved_at_utc":datetime.now(timezone.utc).isoformat()}
⋮----
endpoints = {"pro_players":"https://api.opendota.com/api/proPlayers",
⋮----
def fetch_stadium_weather(latitude, longitude, kickoff, timezone_name="auto")
⋮----
# Forecast and archive use the same hourly fields. No venue is inferred.
query = urllib.parse.urlencode({
⋮----
def fetch_transfermarkt_news(country="at", limit=30)
⋮----
country = str(country).lower()
⋮----
limit = min(max(int(limit), 1), 50)
domain = "www.transfermarkt.at" if country == "at" else "www.transfermarkt.de"
url = "https://" + domain + "/rss/news"
⋮----
root = ET.fromstring(xml_text)
items = []
⋮----
def val(tag)
⋮----
el = node.find(tag)
````

## File: wbr/apifootball.html
````html
<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#080e19"><title>WBR · API-Football Test</title><style>
:root{color-scheme:dark}body{margin:0;background:#080e19;color:#eef4ff;font:15px/1.5 system-ui,Arial}.wrap{max-width:760px;margin:auto;padding:18px}.card{background:#101a2b;border:1px solid #243550;border-radius:14px;padding:16px;margin:14px 0}h1{font-size:21px}label{display:block;margin:12px 0 5px;color:#91a4c2}input,select,button{font:inherit;border-radius:9px;padding:11px;border:1px solid #344a68;background:#0b1524;color:#eef4ff;width:100%;box-sizing:border-box}button{background:#36d6cf;color:#04161c;font-weight:750;border:0;margin-top:12px}.muted{color:#91a4c2}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#050a12;padding:12px;border-radius:9px;font-size:12px}.ok{color:#a6e36b}.err{color:#ff737b}
</style></head><body><main class="wrap"><h1>WBR · API-Football Verbindungstest</h1><p class="muted">Der API-Football-Key bleibt serverseitig in Render. Hier wird nur dein WBR_SYNC_TOKEN für den geschützten Test verwendet.</p>
<section class="card"><label for="token">WBR_SYNC_TOKEN</label><input id="token" type="password" autocomplete="off" placeholder="Dein Render-Sync-Token">
<label for="mode">Abruf auswählen</label><select id="mode"><option value="status">Account / API-Key Status (kein Tageskontingent)</option><option value="date">Fixtures für heute</option><option value="live">Alle aktuell live gemeldeten Spiele</option></select>
<button id="run">API-Football testen</button><p class="muted" id="status">Noch kein Test ausgeführt.</p></section>
<section class="card"><h2>Ergebnis</h2><pre id="result">Noch keine Daten.</pre></section></main>
<script>
const $=id=>document.getElementById(id);
$('run').onclick=async()=>{const token=$('token').value.trim();if(!token){$('status').textContent='Bitte WBR_SYNC_TOKEN eingeben.';return;}$('run').disabled=true;$('status').textContent='API-Football wird abgefragt …';try{const r=await fetch('https://wbr-backend-4l4n.onrender.com/api/v1/apifootball/sync',{method:'POST',headers:{'Content-Type':'application/json','X-WBR-Sync-Token':token},body:JSON.stringify({mode:$('mode').value})});const d=await r.json();if(!r.ok)throw new Error(JSON.stringify(d));$('status').innerHTML='<span class="ok">Erfolgreiche Antwort von API-Football.</span>';$('result').textContent=JSON.stringify(d,null,2)}catch(e){$('status').innerHTML='<span class="err">'+e.message+'</span>'}finally{$('run').disabled=false}};
</script></body></html>
````

## File: wbr/index.html
````html
<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0a1220"><meta name="description" content="WORLDWIDE BETTING RADAR – unabhängiges Multi-Sport-Daten- und Prognose-Dashboard"><link rel="manifest" href="./manifest.webmanifest"><title>WORLDWIDE BETTING RADAR</title>
<style>
:root{--bg:#080e19;--p:#101a2b;--p2:#142239;--line:#243550;--t:#eef4ff;--m:#91a4c2;--c:#36d6cf;--g:#a6e36b;--o:#f3ad56;--r:#ff737b}*{box-sizing:border-box}body{margin:0;background:radial-gradient(900px 400px at 70% -10%,#16334b,transparent 60%),var(--bg);color:var(--t);font:14px/1.5 system-ui,Arial}.shell{max-width:1500px;margin:auto;padding:16px}.top,.hero,.toolbar,.actions,.nav,.teamcell,.row{display:flex;gap:10px;align-items:center}.top,.hero{justify-content:space-between}.top{padding:8px 0 16px;border-bottom:1px solid var(--line);flex-wrap:wrap}.brand{display:flex;gap:12px;align-items:center}.logo{width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,var(--c),#3b7eea);display:grid;place-items:center;color:#06131e;font-weight:900;font-size:19px}.brand h1{font-size:17px;letter-spacing:.08em;margin:0}.muted,small{color:var(--m)}.status{font-size:12px;color:var(--m)}button,input,select{font:inherit}.btn,.field{border:1px solid var(--line);border-radius:9px;background:#14243a;color:var(--t);padding:9px 12px}.btn{cursor:pointer}.btn.primary{background:var(--c);color:#04161c;font-weight:750;border-color:var(--c)}.nav{overflow:auto;padding:14px 0}.nav button{white-space:nowrap;border:1px solid transparent;background:none;color:var(--m);padding:9px 12px;border-radius:9px}.nav button.active{background:#12283a;border-color:#23505a;color:var(--c)}.page{display:none}.page.active{display:block}.hero{margin:10px 0 16px;flex-wrap:wrap}.hero h2{margin:0;font-size:23px}.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}.two{display:grid;grid-template-columns:1.2fr .8fr;gap:12px}.three{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.card{background:linear-gradient(160deg,#132139,#0e1828);border:1px solid var(--line);border-radius:14px;padding:14px;min-width:0}.label{font-size:11px;color:var(--m);letter-spacing:.08em;text-transform:uppercase}.metric{font-size:26px;font-weight:750;margin:8px 0}.section{margin-top:14px}.notice,.empty{border:1px solid #23505a;background:#10252d;color:#b7eeeb;border-radius:11px;padding:12px}.empty{border-style:dashed;background:transparent;color:var(--m);text-align:center;padding:24px}.pill{display:inline-block;border:1px solid var(--line);border-radius:99px;padding:3px 8px;color:var(--m);font-size:11px}.good{color:var(--g);border-color:#476a3b}.warn{color:var(--o);border-color:#6d512d}.bad{color:var(--r);border-color:#704047}.toolbar{flex-wrap:wrap;margin:12px 0}.field{background:#0b1524;min-width:120px}.tablewrap{overflow:auto;border:1px solid var(--line);border-radius:11px}table{border-collapse:collapse;width:100%;min-width:720px}th,td{text-align:left;padding:10px;border-bottom:1px solid #1e3048;white-space:nowrap}th{font-size:10px;color:var(--m);text-transform:uppercase;background:#101b2d}td{font-size:12px}tr:last-child td{border:0}.matchrow{cursor:pointer}.matchrow:hover{background:#15253a}.teamcell{gap:6px}.teamlogo,.fallback{width:23px;height:23px;object-fit:contain;display:inline-grid;place-items:center;vertical-align:middle}.fallback{border:1px solid #40516b;border-radius:50%;font-size:9px;color:#a8bbd5;background:#17263a;font-weight:700}.hide{display:none!important}.footer{text-align:center;color:#7185a4;padding:25px;font-size:11px}@media(max-width:850px){.grid{grid-template-columns:repeat(2,1fr)}.two{grid-template-columns:1fr}.top{align-items:flex-start}.hero{align-items:flex-start}}@media(max-width:520px){.shell{padding:10px}.grid,.three{grid-template-columns:1fr 1fr}.metric{font-size:22px}.brand h1{font-size:14px}}
</style></head><body><div class="shell">
<header class="top"><div class="brand"><div class="logo">W</div><div><h1>WORLDWIDE BETTING RADAR</h1><small>Multi-Sport Intelligence · unabhängige Chrome-App</small></div></div><div class="actions"><span class="status" id="globalStatus">Keine frischen Live-Daten</span><button class="btn" id="importBtn">Daten importieren</button><input id="fileInput" class="hide" type="file" accept=".json,.csv"></div></header>
<nav class="nav" id="nav"><button class="active" data-page="dashboard">Dashboard</button><button data-page="live">Live Center</button><button data-page="fixtures">Weltweiter Spielplan</button><button data-page="match">Matchcenter</button><button data-page="leagues">Ligen</button><button data-page="odds">Quotenradar</button><button data-page="models">Prognosen</button><button data-page="backtest">Backtesting</button><button data-page="sources">Daten & Quellen</button></nav>
<section class="page active" id="dashboard"><div class="hero"><div><h2>Worldwide Radar</h2><small>Alle verfügbaren Daten – ohne erfundene Live-Stände oder Quoten</small></div><span class="pill" id="dataStamp">Noch keine Daten geladen</span></div><div class="notice">Datenintegrität aktiv: fehlende Felder bleiben NULL / nicht verfügbar. Live nur mit Quelle und aktuellem Abrufzeitpunkt. Prognosen nur nach Eligibility-Freigabe.</div><div class="grid section"><div class="card"><div class="label">Spiele</div><div class="metric" id="mMatches">—</div><small>Importierte Fixtures</small></div><div class="card"><div class="label">Live-Spiele</div><div class="metric" id="mLive">—</div><small>Quelle + Zeitstempel, max. 10 min alt</small></div><div class="card"><div class="label">Wettbewerbe</div><div class="metric" id="mLeagues">—</div><small>Dynamisch aus gelieferten Daten</small></div><div class="card"><div class="label">Quoten</div><div class="metric" id="mOdds">—</div><small>Mit Anbieter und Zeitpunkt</small></div></div><div class="two section"><div class="card"><h3>Live Center</h3><div id="dashLive" class="empty">Keine frischen, quellenbelegten Live-Daten.</div></div><div class="card"><h3>Modellstatus</h3><p>V14 · Referenzmodell</p><span class="pill warn">Produktivfreigabe zu prüfen</span><p>V6 / V3 · getrennte Research-Kandidaten</p><span class="pill">Nicht produktiv</span><p>V15.x · Datenqualität und Eligibility</p><p>V16 · Quotenimport / Quellen-Audit</p></div></div></section>
<section class="page" id="live"><div class="hero"><div><h2>Live Center</h2><small>Nur aktuelle In-Play-Datensätze mit Quellenbeleg</small></div></div><div class="toolbar"><select class="field" id="liveSport"><option value="">Alle Sportarten</option></select><select class="field" id="liveLeague"><option value="">Alle Ligen</option></select><input class="field" id="liveSearch" placeholder="Team / Liga suchen"></div><div id="liveTable" class="empty">Keine Live-Daten verfügbar.</div></section>
<section class="page" id="fixtures"><div class="hero"><div><h2>Weltweiter Spielplan</h2><small>Alle importierten Wettbewerbe – keine starre Liga-Auswahl</small></div><span class="pill" id="fixtureCount">0 Spiele</span></div><div class="toolbar"><input class="field" type="date" id="dateFilter"><select class="field" id="sportFilter"><option value="">Alle Sportarten</option></select><select class="field" id="leagueFilter"><option value="">Alle Wettbewerbe</option></select><input class="field" id="teamFilter" placeholder="Team suchen"></div><div id="fixtureTable" class="empty">Noch keine Fixtures importiert.</div></section>
<section class="page" id="match"><div class="hero"><div><h2>Matchcenter</h2><small>Übersicht · Events · sportartspezifische Statistiken</small></div></div><div id="matchDetail" class="empty">Wähle ein Spiel aus dem Spielplan.</div></section>
<section class="page" id="leagues"><div class="hero"><div><h2>Ligen & Wettbewerbe</h2><small>Nur tatsächlich gelieferte Wettbewerbe</small></div></div><div id="leagueTable" class="empty">Keine Wettbewerbsdaten geladen.</div></section>
<section class="page" id="odds"><div class="hero"><div><h2>Quotenradar</h2><small>Preisvergleich und EV – nur mit validierter, zeitlich passender Datenbasis</small></div></div><div class="notice">Bet% und Money% werden nicht geschätzt. EV bleibt gesperrt, wenn Quote, Quelle, Zeitstempel oder freigegebene Modellwahrscheinlichkeit fehlen.</div><div id="oddsTable" class="empty section">Keine Quoten geladen.</div></section>
<section class="page" id="models"><div class="hero"><div><h2>Modelle & Prognosen</h2><small>V14 Referenz · V6/V3 getrennt · V15.8 Forecast Gate</small></div></div><div class="three"><div class="card"><h3>V14</h3><span class="pill good">Referenz</span></div><div class="card"><h3>V6</h3><span class="pill">Research</span></div><div class="card"><h3>V3</h3><span class="pill">Research</span></div></div><div class="card section"><h3>Forecasts</h3><div id="forecastTable" class="empty">Keine Forecast-Datensätze geladen.</div></div></section>
<section class="page" id="backtest"><div class="hero"><div><h2>Backtesting & Modellkontrolle</h2></div></div><div class="grid"><div class="card"><div class="label">Brier Score</div><div class="metric" id="brier">—</div></div><div class="card"><div class="label">Log Loss</div><div class="metric" id="logloss">—</div></div><div class="card"><div class="label">Trefferquote</div><div class="metric" id="hitRate">—</div></div><div class="card"><div class="label">CLV / ROI</div><div class="metric">—</div></div></div><div class="card section" id="backtestNote">Keine vollständigen Forecast-/Outcome-Daten.</div></section>
<section class="page" id="sources"><div class="hero"><div><h2>Datenquellen & Qualität</h2></div></div><div class="notice">API-Schlüssel gehören ausschließlich serverseitig in Secrets. Diese Browser-App speichert keine API-Keys.</div><div class="card section"><p>SportAPI.ai · Live / Fixtures – Verbindung separat prüfen</p><p>MoviOdds · Quoten – echte Snapshots erforderlich</p><p>football-data.org · Fixtures / Ergebnisse – Free-Tier limitiert</p><p>SportScore · Scores / Events – Attribution beachten</p><p>OpenLigaDB · Deutschland – Lizenzbedingungen beachten</p><p>API-Football · Kontingent schonen</p><p>Open-Matchday / Football-Data.co.uk · Researchdaten; Nutzungsrechte beachten</p></div><div class="card section"><h3>Lokale Datenverwaltung</h3><p class="muted">Importierte Daten bleiben in diesem Browserprofil. Noch kein zentraler Server-Sync.</p><button class="btn primary" id="exportBtn">Daten exportieren</button> <button class="btn" id="clearBtn">Lokale Daten löschen</button> <span id="localCount" class="muted">0 Datensätze</span></div></section>
<div class="footer">WBR · Datenquellen, Zeitpunkte und Modellstatus müssen nachvollziehbar bleiben. Keine Gewinnversprechen.</div></div>
<script>
const S={matches:[],odds:[],forecasts:[],teams:[],leagues:[],selected:null},$=id=>document.getElementById(id),txt=x=>String(x??'').trim(),esc=x=>txt(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const val=(o,...ks)=>{if(!o)return null;for(const k of ks){if(o[k]!==undefined&&o[k]!==null&&o[k]!=='')return o[k];const f=Object.keys(o).find(x=>x.toLowerCase()===k.toLowerCase());if(f&&o[f]!==''&&o[f]!=null)return o[f]}return null};
const dateOf=m=>val(m,'kickoff_utc','kickoff','date','utcDate','matchDate','startTime')||'',leagueOf=m=>val(m,'competition_name','competition','league','league_name','tournament')||'Unbekannter Wettbewerb',sportOf=m=>val(m,'sport','sport_type')||'Fußball',statusOf=m=>String(val(m,'status','state')||'').toLowerCase().replace(/[ -]/g,'_');
function isLive(m){const s=statusOf(m),live=/^(live|in_play|inplay|1h|2h|ht|half_time|q[1-4]|period_[1-3]|overtime)$/.test(s),src=val(m,'source','provider'),stamp=val(m,'retrieved_at_utc','retrieved_at','updated_at','last_updated');if(!live||!src||!stamp)return false;const age=Date.now()-Date.parse(stamp);return Number.isFinite(age)&&age>=-60000&&age<=600000}
function teamFor(m,side){const id=val(m,side+'_team_id',side==='home'?'homeTeamId':'awayTeamId');return id==null?null:S.teams.find(t=>String(val(t,'team_id','id'))===String(id))}
function badge(m,side){const t=teamFor(m,side),name=val(m,side==='home'?'homeTeam':'awayTeam',side,side+'_team')||'Team',logo=t&&val(t,'logo_url','crest','image_url');return logo?'<img class="teamlogo" src="'+esc(logo)+'" alt="'+esc(name)+'" onerror="this.outerHTML=\'<span class=fallback>?</span>\'">':'<span class="fallback" title="Kein verifiziertes Teamlogo">'+esc(name.slice(0,2).toUpperCase())+'</span>'}
function table(rows,heads,fn){return '<div class="tablewrap"><table><thead><tr>'+heads.map(x=>'<th>'+x+'</th>').join('')+'</tr></thead><tbody>'+rows.map(fn).join('')+'</tbody></table></div>'}
function matchRows(list){return table(list,['Datum','Sport','Wettbewerb','Heim','Score','Auswärts','Status','Quelle / Abruf'],m=>'<tr class="matchrow" data-id="'+esc(val(m,'id','match_id','fixture_id')||'')+'"><td>'+esc(dateOf(m)||'—')+'</td><td>'+esc(sportOf(m))+'</td><td>'+esc(leagueOf(m))+'</td><td><span class="teamcell">'+badge(m,'home')+esc(val(m,'homeTeam','home','home_team')||'—')+'</span></td><td><b>'+esc(val(m,'score','result','ft_score')??(val(m,'ft_home')!=null&&val(m,'ft_away')!=null?val(m,'ft_home')+':'+val(m,'ft_away'):'—'))+'</b></td><td><span class="teamcell">'+badge(m,'away')+esc(val(m,'awayTeam','away','away_team')||'—')+'</span></td><td><span class="pill '+(isLive(m)?'good':'warn')+'">'+esc(val(m,'status')||'unknown')+'</span></td><td>'+esc(val(m,'source','provider')||'Quelle fehlt')+'<br><small>'+esc(val(m,'retrieved_at_utc','retrieved_at','updated_at')||'Zeitpunkt fehlt')+'</small></td></tr>')}
function save(){localStorage.setItem('wbr_chrome_v1',JSON.stringify(S));$('localCount').textContent=S.matches.length+' Spiele · '+S.odds.length+' Quoten · '+S.forecasts.length+' Forecasts'}
function parseCSV(t){const lines=t.replace(/^\uFEFF/,'').split(/\r?\n/).filter(Boolean),sep=(lines[0].match(/;/g)||[]).length>(lines[0].match(/,/g)||[]).length?';':',',row=s=>{let a=[],v='',q=false;for(let i=0;i<s.length;i++){const c=s[i];if(c==='"'&&s[i+1]==='"'&&q){v+='"';i++}else if(c==='"')q=!q;else if(c===sep&&!q){a.push(v);v=''}else v+=c}a.push(v);return a},h=row(lines.shift()).map(x=>x.trim());return lines.map(l=>Object.fromEntries(row(l).map((v,i)=>[h[i],v])))}
function importData(d){const r=Array.isArray(d)?{matches:d}:d;for(const k of ['matches','odds','forecasts','teams','leagues'])if(Array.isArray(r[k]))S[k]=r[k]}
function importCSV(t){const a=parseCSV(t);if(!a.length)return;const k=Object.keys(a[0]).join('|').toLowerCase();if(/odds|decimal|bookmaker/.test(k))S.odds=a;else if(/probability|forecast|prediction/.test(k))S.forecasts=a;else S.matches=a}
function opts(id,arr,label){const s=$(id),old=s.value;s.innerHTML='<option value="">'+label+'</option>'+Array.from(new Set(arr.map(txt).filter(Boolean))).sort().map(x=>'<option>'+esc(x)+'</option>').join('');if([...s.options].some(o=>o.value===old))s.value=old}
function render(){const live=S.matches.filter(isLive);$('mMatches').textContent=S.matches.length||'—';$('mLive').textContent=live.length||'—';$('mLeagues').textContent=new Set(S.matches.map(leagueOf)).size||'—';$('mOdds').textContent=S.odds.length||'—';$('dataStamp').textContent=S.matches.length||S.odds.length?'Lokaler Import · '+new Date().toLocaleString():'Noch keine Daten geladen';$('globalStatus').textContent=live.length?live.length+' frische Live-Datensätze':'Keine frischen Live-Daten';$('dashLive').innerHTML=live.length?matchRows(live.slice(0,6)):'Keine frischen, quellenbelegten Live-Daten.';$('fixtureCount').textContent=S.matches.length+' Spiele';opts('sportFilter',S.matches.map(sportOf),'Alle Sportarten');opts('liveSport',S.matches.map(sportOf),'Alle Sportarten');opts('leagueFilter',S.matches.map(leagueOf),'Alle Wettbewerbe');opts('liveLeague',S.matches.map(leagueOf),'Alle Ligen');
const q=$('teamFilter').value.toLowerCase(),sp=$('sportFilter').value,lg=$('leagueFilter').value,dt=$('dateFilter').value,filtered=S.matches.filter(m=>(!q||JSON.stringify(m).toLowerCase().includes(q))&&(!sp||sportOf(m)===sp)&&(!lg||leagueOf(m)===lg)&&(!dt||dateOf(m).slice(0,10)===dt));$('fixtureTable').innerHTML=filtered.length?matchRows(filtered):'Keine passenden Spiele für diesen Filter.';const lq=$('liveSearch').value.toLowerCase(),ls=$('liveSport').value,ll=$('liveLeague').value,lf=live.filter(m=>(!lq||JSON.stringify(m).toLowerCase().includes(lq))&&(!ls||sportOf(m)===ls)&&(!ll||leagueOf(m)===ll));$('liveTable').innerHTML=lf.length?matchRows(lf):'Keine frischen Live-Spiele.';
const leagues=[...new Set(S.matches.map(leagueOf))];$('leagueTable').innerHTML=leagues.length?table(leagues,['Wettbewerb','Sportart','Spiele'],l=>'<tr><td>'+esc(l)+'</td><td>'+esc(sportOf(S.matches.find(m=>leagueOf(m)===l)))+'</td><td>'+S.matches.filter(m=>leagueOf(m)===l).length+'</td></tr>'):'Keine Wettbewerbe geladen.';renderOdds();renderForecasts();renderBacktest()}
function approvedProb(o){const id=val(o,'match_id','event_id','fixture_id'),market=String(val(o,'market')||'').toLowerCase(),sel=String(val(o,'selection','outcome')||'').toLowerCase(),f=S.forecasts.find(x=>String(val(x,'match_id','event_id','fixture_id'))===String(id)&&String(val(x,'market')||'').toLowerCase()===market&&String(val(x,'selection','outcome')||'').toLowerCase()===sel&&val(x,'productionApproved')===true&&val(x,'eligible')===true&&val(x,'validation_status')==='VALIDATED');if(!f)return null;const p=Number(val(f,'probability','p'));return Number.isFinite(p)&&p>0&&p<1?p:null}
function renderOdds(){const a=S.odds.map(o=>{const price=Number(val(o,'odds','price','decimal_odds')),p=approvedProb(o),stamp=val(o,'observed_at_utc','timestamp','captured_at','updated_at'),ok=Number.isFinite(price)&&price>1&&!!val(o,'source','provider')&&!!val(o,'bookmaker')&&!!stamp;return {o,price,p,ev:ok&&p!==null?(p*price-1)*100:null,ok}});$('oddsTable').innerHTML=a.length?table(a,['Spiel','Markt','Anbieter','Quote','Modell %','EV / Entscheidung','Zeitpunkt'],x=>'<tr><td>'+esc(val(x.o,'match','event','fixture','match_id')||'—')+'</td><td>'+esc(val(x.o,'market','selection')||'—')+'</td><td>'+esc(val(x.o,'bookmaker','provider')||'—')+'</td><td>'+(x.ok?x.price.toFixed(2):'—')+'</td><td>'+(x.p===null?'—':(x.p*100).toFixed(1)+'%')+'</td><td>'+(x.ev===null?'<span class="pill warn">NO BET · nicht freigegeben</span>':x.ev.toFixed(1)+'%')+'</td><td>'+esc(val(x.o,'observed_at_utc','timestamp','captured_at','updated_at')||'Zeitpunkt fehlt')+'</td></tr>'):'Keine Quoten geladen.'}
function renderForecasts(){$('forecastTable').innerHTML=S.forecasts.length?table(S.forecasts,['Spiel','Modell','Markt','Wahrscheinlichkeit','Status'],f=>'<tr><td>'+esc(val(f,'match','fixture','match_id')||'—')+'</td><td>'+esc(val(f,'model_version','model')||'—')+'</td><td>'+esc(val(f,'market','selection')||'—')+'</td><td>'+esc(val(f,'probability','p')??'—')+'</td><td><span class="pill warn">'+(val(f,'productionApproved')===true&&val(f,'eligible')===true&&val(f,'validation_status')==='VALIDATED'?'VALIDATED':'NO BET / Research')+'</span></td></tr>'):'Keine Forecast-Datensätze geladen.'}
function renderBacktest(){const a=S.forecasts.filter(f=>val(f,'outcome','actual')!==null&&val(f,'probability','p')!==null);let b=0,ll=0,hit=0,n=0;for(const f of a){const p=Number(val(f,'probability','p')),y=Number(val(f,'outcome','actual'));if(!(p>0&&p<1)||![0,1].includes(y))continue;b+=(p-y)**2;ll+=-(y*Math.log(p)+(1-y)*Math.log(1-p));hit+=(p>=.5?1:0)===y;n++}if(n){$('brier').textContent=(b/n).toFixed(4);$('logloss').textContent=(ll/n).toFixed(4);$('hitRate').textContent=(100*hit/n).toFixed(1)+'%';$('backtestNote').textContent=n+' binäre Fälle ausgewertet. Zeitliche Trennung und Marktdefinition zusätzlich prüfen.'}else $('backtestNote').textContent='Keine vollständigen binären Forecast-/Outcome-Daten. Keine Kennzahlen geschätzt.'}
function showMatch(id){const m=S.matches.find(x=>String(val(x,'id','match_id','fixture_id')||'')===String(id));if(!m)return;const st=val(m,'statistics','stats')||{},ev=val(m,'events')||[],sport=sportOf(m).toLowerCase(),fields=sport.includes('basket')?['points','rebounds','assists','steals','blocks','turnovers','field_goal_percentage','three_point_percentage']:sport.includes('hockey')?['shots','shots_on_goal','hits','penalties','power_plays','faceoff_percentage','saves']:sport.includes('tennis')?['aces','double_faults','first_serve_percentage','break_points','winners']:['possession','shots','shots_on_target','shots_off_target','blocked_shots','xg','corners','fouls','offsides','yellow_cards','red_cards','saves','pass_accuracy','attacks','dangerous_attacks'];$('matchDetail').innerHTML='<h3>'+badge(m,'home')+' '+esc(val(m,'homeTeam','home','home_team')||'Home')+' vs '+badge(m,'away')+' '+esc(val(m,'awayTeam','away','away_team')||'Away')+'</h3><p class="muted">'+esc(leagueOf(m))+' · '+esc(dateOf(m))+' · '+esc(val(m,'source','provider')||'Quelle fehlt')+' · '+esc(val(m,'retrieved_at_utc','retrieved_at','updated_at')||'Zeitpunkt fehlt')+'</p><div class="grid"><div class="card"><div class="label">Score</div><div class="metric">'+esc(val(m,'score','result','ft_score')??'—')+'</div></div><div class="card"><div class="label">Status</div><div class="metric">'+esc(val(m,'status')||'unknown')+'</div></div><div class="card"><div class="label">Minute / Periode</div><div class="metric">'+esc(val(m,'minute','elapsed','period')??'—')+'</div></div><div class="card"><div class="label">Sport</div><div class="metric">'+esc(sportOf(m))+'</div></div></div><div class="card section"><h3>Statistiken</h3>'+table(fields,['Feld','Wert'],k=>'<tr><td>'+esc(k.replaceAll('_',' '))+'</td><td>'+(val(st,k)===null?'nicht verfügbar':esc(val(st,k)))+'</td></tr>')+'</div><div class="card section"><h3>Events</h3>'+(ev.length?table(ev,['Zeit','Ereignis','Team','Spieler'],e=>'<tr><td>'+esc(val(e,'minute','time','elapsed')??'—')+'</td><td>'+esc(val(e,'type','event','detail')??'—')+'</td><td>'+esc(val(e,'team','team_name')??'—')+'</td><td>'+esc(val(e,'player','player_name')??'—')+'</td></tr>'):'Keine Events geliefert.')+'</div>';page('match')}
function page(id){document.querySelectorAll('.page').forEach(x=>x.classList.toggle('active',x.id===id));document.querySelectorAll('.nav button').forEach(x=>x.classList.toggle('active',x.dataset.page===id))}
$('nav').addEventListener('click',e=>{const b=e.target.closest('[data-page]');if(b)page(b.dataset.page)});document.addEventListener('click',e=>{const tr=e.target.closest('tr.matchrow');if(tr)showMatch(tr.dataset.id)});$('importBtn').onclick=()=>$('fileInput').click();$('fileInput').onchange=async e=>{const f=e.target.files[0];if(!f)return;try{const t=await f.text();f.name.toLowerCase().endsWith('.csv')?importCSV(t):importData(JSON.parse(t));save();render();alert('Import abgeschlossen. Datenqualität und Feldzuordnung bitte prüfen.')}catch(err){alert('Importfehler: '+err.message)}e.target.value=''};['dateFilter','sportFilter','leagueFilter','teamFilter','liveSport','liveLeague','liveSearch'].forEach(id=>$(id).addEventListener('input',render));$('exportBtn').onclick=()=>{const a=document.createElement('a'),u=URL.createObjectURL(new Blob([JSON.stringify(S,null,2)],{type:'application/json'}));a.href=u;a.download='wbr-data-export.json';a.click();URL.revokeObjectURL(u)};$('clearBtn').onclick=()=>{if(confirm('Alle lokalen WBR-Daten löschen?')){localStorage.removeItem('wbr_chrome_v1');location.reload()}};try{const x=JSON.parse(localStorage.getItem('wbr_chrome_v1')||'{}');for(const k of ['matches','odds','forecasts','teams','leagues'])if(Array.isArray(x[k]))S[k]=x[k]}catch{}render();
</script></body></html>
````

## File: wbr/manifest.webmanifest
````
{"name":"WORLDWIDE BETTING RADAR","short_name":"WBR","start_url":"./","scope":"./","display":"standalone","background_color":"#080e19","theme_color":"#0a1220","description":"Independent multi-sport data and prediction dashboard"}
````

## File: wbr/providers.html
````html
<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#080e19"><title>WBR · Anbieter-Zentrale</title><style>
:root{color-scheme:dark}*{box-sizing:border-box}body{margin:0;background:#080e19;color:#eef4ff;font:15px/1.5 system-ui,Arial}.wrap{max-width:900px;margin:auto;padding:18px}.top{padding:8px 0 16px}h1{font-size:24px;margin:0 0 8px}.muted{color:#9aabc4}.summary{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0}.pill{border:1px solid #30425e;border-radius:99px;padding:5px 10px;color:#a9bdd9;font-size:12px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}.card{background:#101a2b;border:1px solid #263954;border-radius:13px;padding:15px}.card h2{font-size:17px;margin:0 0 5px}.cat{color:#a8b8d0;min-height:44px}.status{font-size:13px;color:#f0bd70;margin:10px 0}.links{display:flex;gap:12px;flex-wrap:wrap;margin-top:12px}.links a{color:#5ce0d4;text-decoration:none}.links a:hover{text-decoration:underline}.note{font-size:13px;color:#8ea1bd;margin-top:18px}input{width:100%;padding:12px;border:1px solid #344a68;border-radius:9px;background:#0b1524;color:#fff;margin:8px 0 14px}
</style></head><body><main class="wrap"><header class="top"><h1>WBR · Anbieter-Zentrale</h1><div class="muted">Offizielle Webseiten, API-Dashboards und Dokumentationen unserer Datenquellen.</div><div class="summary"><span class="pill">18 Einträge</span><span class="pill">Links geprüft, wo verfügbar</span><span class="pill">Keine Zugangsdaten gespeichert</span></div><input id="search" placeholder="Anbieter suchen …"></header><section class="grid" id="grid"></section><p class="note">Wichtig: Ein Link oder Katalogeintrag bedeutet nicht, dass eine Datenintegration aktiv ist. Nur ausdrücklich als Adapter vorhanden markierte Quellen haben bereits Code; auch diese müssen mit einem echten Schlüssel erfolgreich getestet werden. Unbestätigte Kandidaten bleiben ohne erfundene Links. PuntersEdge ist auf Wunsch nicht mehr Teil dieser Anbieterübersicht.</p></main><script>
const providers=[{"name":"API-Football","category":"Spielpläne · Live · Stats · Quoten","status":"Adapter vorhanden – Key noch nicht verifiziert","home":"https://www.api-football.com/","dashboard":"https://dashboard.api-football.com/","docs":"https://www.api-football.com/documentation-v3"},{"name":"SportAPI.ai","category":"Fußball · Basketball · Fixtures · Live","status":"Adapter vorhanden – Key noch nicht verifiziert","home":"https://sportapi.ai/","dashboard":"https://sportapi.ai/dashboard","docs":"https://sportapi.ai/docs"},{"name":"GOAL API","category":"Fußball · Live Scores · Fixtures · Stats","status":"Adapter noch offen","home":"https://goal-api.com/","docs":"https://goal-api.com/"},{"name":"SportScore","category":"Live Scores · Fixtures · Tabellen · Spieler","status":"Adapter noch offen","home":"https://sportscore.com/","docs":"https://sportscore.com/developers/api/"},{"name":"football-data.org","category":"Fußball · Wettbewerbe · Fixtures · Tabellen","status":"Adapter noch offen","home":"https://www.football-data.org/","dashboard":"https://www.football-data.org/client/register","docs":"https://www.football-data.org/documentation/api"},{"name":"OpenLigaDB","category":"Kostenlose Fußball-Spielstände und Spielpläne","status":"Adapter noch offen · kein API-Key laut Doku","home":"https://www.openligadb.de/","docs":"https://api.openligadb.de/index.html"},{"name":"Football-Data.co.uk","category":"Historische Ergebnisse · Quoten · CSV","status":"CSV-Importer offen · Nutzungsbedingungen prüfen","home":"https://www.football-data.co.uk/","docs":"https://www.football-data.co.uk/data"},{"name":"The Odds API","category":"Sportwettenquoten · Bookmaker · historische Daten","status":"Adapter noch offen","home":"https://the-odds-api.com/","dashboard":"https://the-odds-api.com/liveapi/guides/v4/","docs":"https://the-odds-api.com/liveapi/guides/v4/"},{"name":"Sportmonks","category":"Fußball · Live · Stats · optional Quoten","status":"Adapter noch offen · Free-Zugang begrenzt","home":"https://www.sportmonks.com/football-api/","dashboard":"https://my.sportmonks.com/","docs":"https://docs.sportmonks.com/v3"},{"name":"PinnWire","category":"Pinnacle-Quoten · REST · SSE · WebSocket","status":"Kandidat · API-Dokumentation vorhanden","home":"https://pinnwire.com/","docs":"https://pinnwire.com/docs.html"},{"name":"MoviOdds","category":"Quotenquelle","status":"Key-Variable vorhanden · Schnittstelle noch zu verifizieren","home":null},{"name":"Football Charts API","category":"Fußball-Statistiken","status":"Anbieter und API-Dokumentation noch zu verifizieren","home":null},{"name":"PropLine","category":"Quoten / Props – Identität und API-Doku prüfen","status":"Noch nicht verifiziert","home":null},{"name":"OddsPapi","category":"Quoten – Identität und API-Doku prüfen","status":"Noch nicht verifiziert","home":null},{"name":"PinnRadar","category":"Pinnacle-Daten – Identität und API-Doku prüfen","status":"Noch nicht verifiziert","home":null},{"name":"OpenFoot API","category":"Fußballdaten – Identität und API-Doku prüfen","status":"Noch nicht verifiziert","home":null},{"name":"KickoffAPI","category":"Fußballdaten – Identität und API-Doku prüfen","status":"Noch nicht verifiziert","home":null},{"name":"ASA","category":"Sportdaten-Kandidat","status":"Noch nicht verifiziert","home":null},{"name":"Open-Matchday","category":"Offener Daten-/CSV-Import","status":"Importer noch offen","home":null}];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function render(){const q=document.getElementById('search').value.toLowerCase();document.getElementById('grid').innerHTML=providers.filter(p=>(p.name+' '+p.category+' '+p.status).toLowerCase().includes(q)).map(p=>'<article class="card"><h2>'+esc(p.name)+'</h2><div class="cat">'+esc(p.category)+'</div><div class="status">'+esc(p.status)+'</div><div class="links">'+(p.home?'<a target="_blank" rel="noopener" href="'+esc(p.home)+'">Homepage ↗</a>':'')+(p.dashboard?'<a target="_blank" rel="noopener" href="'+esc(p.dashboard)+'">Dashboard ↗</a>':'')+(p.docs?'<a target="_blank" rel="noopener" href="'+esc(p.docs)+'">API-Doku ↗</a>':'')+(!p.home&&!p.dashboard&&!p.docs?'<span class="muted">Offizielle Links noch nicht bestätigt</span>':'')+'</div></article>').join('')}
document.getElementById('search').addEventListener('input',render);render();
</script></body></html>
````

## File: wbr/puntersedge.html
````html
<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#0a1220"><title>WBR · PuntersEdge Test</title>
<style>
:root{color-scheme:dark}body{margin:0;background:#080e19;color:#eef4ff;font:15px/1.5 system-ui,Arial}.wrap{max-width:760px;margin:auto;padding:18px}.card{background:#101a2b;border:1px solid #243550;border-radius:14px;padding:16px;margin:14px 0}h1{font-size:20px}label{display:block;margin:12px 0 5px;color:#91a4c2}input,select,button{font:inherit;border-radius:9px;padding:11px;border:1px solid #344a68;background:#0b1524;color:#eef4ff;width:100%;box-sizing:border-box}button{background:#36d6cf;color:#04161c;font-weight:750;border:0;margin-top:12px}button:disabled{opacity:.45}.checks{display:flex;gap:16px;flex-wrap:wrap}.checks label{display:flex;gap:7px;align-items:center}.checks input{width:auto}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#050a12;padding:12px;border-radius:9px;font-size:12px}.muted{color:#91a4c2}.ok{color:#a6e36b}.err{color:#ff737b}.warn{color:#f3ad56}
</style></head><body><main class="wrap">
<h1>WBR · PuntersEdge Prematch-Quoten</h1>
<p class="muted">Der API-Key bleibt ausschließlich auf Render. Hier wird nur dein WBR-Sync-Token für die Anfrage verwendet und nicht gespeichert.</p>
<section class="card">
<label for="token">WBR_SYNC_TOKEN</label><input id="token" type="password" autocomplete="off" placeholder="Dein Render-Sync-Token">
<button id="catalog">Sportarten-Katalog laden (1 Credit)</button><p id="catalogStatus" class="muted">Noch kein Katalog geladen.</p>
<label for="sport">Sportart / sport_key</label><select id="sport" disabled><option value="">Zuerst Katalog laden</option></select>
<label>Märkte (1 Credit pro Markt)</label><div class="checks">
<label><input type="checkbox" value="h2h" checked> H2H</label>
<label><input type="checkbox" value="spreads"> Spreads</label>
<label><input type="checkbox" value="totals"> Totals</label>
</div>
<button id="fetch" disabled>Prematch-Quoten abrufen</button>
<p class="muted">Nur Prematch. Kein Inplay. Es werden ausschließlich ausgewählte Märkte angefragt.</p>
</section>
<section class="card"><h2>Ergebnis</h2><div id="status" class="muted">Warte auf Abruf.</div><pre id="result">Noch keine Daten.</pre></section>
</main>
<script>
const BASE='https://wbr-backend-4l4n.onrender.com';
const $=id=>document.getElementById(id);
const token=()=> $('token').value.trim();
async function post(path,body){const r=await fetch(BASE+path,{method:'POST',headers:{'Content-Type':'application/json','X-WBR-Sync-Token':token()},body:JSON.stringify(body)});const data=await r.json();if(!r.ok)throw new Error(data.message||data.error||('HTTP '+r.status));return data}
$('catalog').onclick=async()=>{if(!token()){ $('catalogStatus').textContent='Bitte zuerst das Sync-Token eingeben.';return;} $('catalog').disabled=true;$('catalogStatus').textContent='Lade Katalog …';try{const sync=await post('/api/v1/sync',{sportapi:false,moviodds:false,puntersedge:true});const pe=(sync.providers||[]).find(x=>x.provider==='PuntersEdge');if(!pe||pe.status!=='OK')throw new Error(JSON.stringify(pe||sync));const r=await fetch(BASE+'/api/v1/puntersedge/sports',{cache:'no-store'});const cat=await r.json();const sports=(cat.sports||[]).filter(x=>x&&x.active!==false&&x.key);$('sport').innerHTML=sports.map(x=>'<option value="'+String(x.key).replace(/[^a-z0-9_]/gi,'')+'">'+String(x.title||x.key)+' · '+String(x.key)+'</option>').join('');$('sport').disabled=!sports.length;$('fetch').disabled=!sports.length;$('catalogStatus').innerHTML='<span class="ok">Katalog geladen: '+sports.length+' Sportarten.</span> Der Katalogabruf hat 1 Credit gekostet.';$('result').textContent=JSON.stringify(pe,null,2)}catch(e){$('catalogStatus').innerHTML='<span class="err">'+e.message+'</span>'}finally{$('catalog').disabled=false}};
$('fetch').onclick=async()=>{const markets=[...document.querySelectorAll('.checks input:checked')].map(x=>x.value);if(!markets.length){$('status').textContent='Bitte mindestens einen Markt wählen.';return;}if(!$('sport').value)return;$('fetch').disabled=true;$('status').textContent='Rufe ausgewählte Prematch-Märkte ab …';try{const data=await post('/api/v1/puntersedge/odds',{sport_key:$('sport').value,markets});$('status').innerHTML='<span class="ok">Abruf erfolgreich · '+data.event_count+' Events · Credits: '+(data.credits_cost??markets.length)+' · verbleibend: '+(data.credits_remaining??'nicht gemeldet')+'</span>';$('result').textContent=JSON.stringify(data,null,2)}catch(e){$('status').innerHTML='<span class="err">'+e.message+'</span>'}finally{$('fetch').disabled=false}};
</script></body></html>
````

## File: wbr/README.md
````markdown
# WORLDWIDE BETTING RADAR – Chrome PWA

Standalone web app under `/wbr/`, independent of Floot/Base44 runtime. Supports JSON/CSV import, local persistence/export, worldwide fixture filtering, ID-mapped team-logo placeholders, source-aware live freshness, matchcenter stats/events, odds and strict forecast eligibility, and Brier/LogLoss on imported binary outcomes.

No fake live results, invented odds, or generated predictions. Browser version is a local-data client only; API secrets and automatic provider synchronization require a secure backend. Install from Android Chrome menu after HTTPS deployment.
````

## File: wbr/sw.js
````javascript

````

## File: wbr/wbr-icon.svg
````xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" rx="112" fill="#101a2b"/><path d="M104 104h80l72 208 72-208h80L296 408h-80z" fill="#36d6cf"/></svg>
````

## File: WBR_FLOOT_PACKAGE/01_ARCHITECTURE.md
````markdown
# WBR Zielarchitektur

## Schichten
1. **Provider Adapter** – je Quelle ein Adapter mit eigener Authentifizierung, Rate-Limit, Retry und Status.
2. **Raw Archive** – unveränderte Antworten mit Provider, Endpoint, Abrufzeit, HTTP-Status und Lizenzkennzeichnung.
3. **Normalizer** – übersetzt Provider-Felder in den kanonischen WBR-Vertrag.
4. **Entity Resolver** – ordnet Wettbewerbe, Teams und Spiele über Provider-IDs und geprüfte Crosswalks zu.
5. **Quality Gate** – prüft Zeit, Saison, Dubletten, Scores, Status, Plausibilität und Konflikte.
6. **WBR Store** – normalisierte Spiele, Teamstamm, Quoten-Snapshots, Modellprognosen und Ergebnis-Historie.
7. **Model & Analytics** – Pre-match, Halbzeit, Live-Modelle, Kalibrierung, EV, CLV und Backtesting.
8. **Presentation** – Live-Center, Matchkarten, Tabellen, Teamlogos, Quotenvergleich und Radar-Dashboard.

## Provider-Rollen
- Live-Ergebnisse/Events: SportAPI.ai als bestehende Quelle; PitchAPI und SportScore als unabhängige Gegenprüfung; OpenFoot als zusätzlicher Fixture-/Statistik-Adapter.
- Statistiken/xG: PitchAPI und OpenFoot nur dort, wo Wettbewerb und Tarif die Felder tatsächlich liefern; API-Football als bestehende Ergänzung.
- Fixtures/Ergebnisse: football-data.org, OpenLigaDB für unterstützte Ligen, Open-Matchday/Football-Data nur nach Lizenzprüfung.
- Quoten: MoviOdds (Bet365-Feed, bereits getestet), PuntersEdge, TipsAudit als Markt-/Fair-Odds-Benchmark, weitere Aggregatoren erst nach konkreter Coverage- und Kostenprüfung.
- TipsAudit ist kein Liveticker und kein vollständiger Multi-Markt-Oddsfeed.

## Live-Aktualisierung
- Nicht alle Provider im gleichen Takt pollen.
- Live-Feeds gemäß dokumentiertem Limit und tatsächlicher Nutzungsquote pollen; bei PitchAPI Live-Abfragen nicht schneller als dokumentierte 10 Sekunden.
- Exponential backoff bei 429/5xx; keine Endlosschleifen.
- Pro Quelle `last_success_at`, `last_error_at`, `latency_ms`, `remaining_quota` (falls geliefert), `stale_after_seconds` führen.
- Bei Ausfall nicht stillschweigend alte Werte als live anzeigen: deutlich `STALE` kennzeichnen.

## Konfliktauflösung
- Mehrere Quellen dürfen nicht blind zusammengeführt werden.
- Scores: Primärquelle plus unabhängige Bestätigung; Widerspruch als `CONFLICT` markieren.
- Status und Spielminute mit `source_updated_at` vergleichen.
- xG und Schussdaten nicht über Anbieter hinweg mitteln, solange Definitionen nicht harmonisiert sind.
- Odds: jede Quote bleibt mit Buchmacher, Markt, Linie, Zeitraum und Beobachtungszeitpunkt separat.

## Sicherheits- und Betriebsregeln
- Secrets ausschließlich serverseitig.
- Frontend bekommt nur bereinigte WBR-Daten, niemals Provider-Keys.
- Keine Browser-CORS-Workarounds mit geheimen Schlüsseln.
- Keine Scraping- oder Zugriffssperren-Umgehung.
- Provider-Lizenzen und Attributionspflichten pro Datensatz/Ansicht beachten.
````

## File: WBR_FLOOT_PACKAGE/02_DATA_CONTRACT.md
````markdown
# WBR Kanonischer Datenvertrag

## Match
```json
{
  "sport": "football",
  "season": "2026/27",
  "competition_id": "canonical-competition-id",
  "competition_name": "Competition Name",
  "source": "provider-name",
  "source_match_id": "provider-match-id",
  "kickoff_utc": "2026-11-24T19:00:00Z",
  "kickoff_source_raw": "2026-11-24T20:00:00+01:00",
  "home_team_id": "canonical-home-team-id",
  "away_team_id": "canonical-away-team-id",
  "home_team_original": "Original provider home name",
  "away_team_original": "Original provider away name",
  "status": "scheduled|live|halftime|finished|postponed|cancelled|unknown",
  "minute": null,
  "ft_home": null,
  "ft_away": null,
  "ht_home": null,
  "ht_away": null,
  "stats": {},
  "quality_flags": [],
  "license_tag": "provider-specific"
}
```

## Odds Quote
```json
{
  "source": "provider-name",
  "source_event_id": "provider-event-id",
  "bookmaker": "bookmaker-name",
  "market": "1x2|totals|btts|team_totals|corners|cards|other",
  "period": "full_time|first_half|second_half|live_period",
  "selection": "home|draw|away|over|under|yes|no|team",
  "line": 2.5,
  "odds_decimal": 1.95,
  "observed_at_utc": "2026-11-24T18:42:00Z",
  "is_live": false,
  "is_opening": false,
  "is_closing": false,
  "raw_quote_id": "provider-quote-id",
  "quality_flags": []
}
```

## Team
```json
{
  "team_id": "canonical-team-id",
  "team_name": "Team Name",
  "competition_ids": [],
  "provider_ids": {
    "api_football": "provider-id",
    "football_data": "provider-id",
    "pitchapi": "provider-id"
  },
  "logo_url": null,
  "logo_source": null,
  "logo_checked_at": null,
  "logo_rights_note": null
}
```

## Modellprognose
```json
{
  "match_id": "canonical-match-id",
  "model_name": "wbr-model-name",
  "model_version": "version",
  "created_at_utc": "2026-11-24T17:00:00Z",
  "market": "1x2",
  "period": "full_time",
  "selection_probabilities": {"home": 0.45, "draw": 0.27, "away": 0.28},
  "fair_odds": {"home": 2.22, "draw": 3.70, "away": 3.57},
  "feature_cutoff_utc": "2026-11-24T16:59:59Z",
  "sample_size": null,
  "quality_flags": []
}
```

## Pflichtregeln
- Fehlende Werte sind `null`, nie 0.
- Wahrscheinlichkeiten müssen zwischen 0 und 1 liegen und je Markt vollständig zusammen 1 ergeben (Rundungstoleranz dokumentieren).
- Decimal odds müssen >1 sein.
- Opening/closing nur markieren, wenn die Quelle es ausdrücklich definiert oder der Snapshot-Zeitpunkt eindeutig belegt ist.
- Bet% und Money% nur speichern, wenn eine echte Quelle die Werte liefert; sonst `null`.
- Provider-ID-Namespace nie vermischen.
- Rohdaten unverändert aufbewahren; jede Normalisierung referenziert Raw-Datensatz.
- Trainingsfeatures nur verwenden, wenn sie vor dem Prognosezeitpunkt verfügbar waren (kein Temporal Leakage).
````

## File: WBR_FLOOT_PACKAGE/04_FLOOT_BATCH_PLAN.md
````markdown
# Floot-Batch-Implementierungsplan

## Batch A – Datenfundament
- Provider-Secrets zentral serverseitig konfigurieren: SPORTAPI_KEY, API_FOOTBALL_KEY, FOOTBALL_DATA_KEY, PITCHAPI_KEY, OPENFOOT_KEY, PUNTERSEDGE_KEY. Namen an tatsächliche Floot-Konventionen anpassen.
- Einheitliches Adapter-Interface: `fetchFixtures`, `fetchLive`, `fetchMatchDetails`, `fetchOdds`, `healthCheck`.
- Raw-Archive, Normalizer, Provider-Status und Quellenattribution.
- Kanonische Team-/Wettbewerbs-/Match-IDs plus Crosswalk-Tabellen.
- Dedupe- und Konfliktregeln implementieren.

## Batch B – Live-Center und Logos
- Live-Center aus SportAPI.ai plus PitchAPI/SportScore Cross-check.
- Live-Status, Minute, HT/FT, Tore, Karten, Wechsel, Schüsse/Ecken/Statistiken nur bei vorhandenen Datenfeldern anzeigen.
- Teamlogo aus Team-Stammdatensatz anhand stabiler Provider-Team-ID laden; Fallback auf Initialen.
- Stale/Conflict-Badges und `last_updated` je Quelle.

## Batch C – Quoten- und Marktmodul
- MoviOdds-Bet365-Quotes zuerst integrieren.
- PuntersEdge nach Prüfung der konkreten Buchmacher-/Marktabdeckung integrieren.
- TipsAudit als Fair-Odds-/Margin-Benchmark separat halten.
- Quote-Snapshots append-only speichern; Opening/Current/Closing nur bei belegter Definition.
- Bet%/Money% bleiben leer, solange keine echte Quelle existiert.

## Batch D – Modelle und Qualität
- Pre-match 1X2, Totals, BTTS, Team-Totals und Halbzeitmärkte nur mit ausreichenden Trainingsdaten.
- Live-Modelle nur mit zeitlich synchronisierten Live-Features.
- Chronologisches Walk-forward, Brier, LogLoss, Calibration, Sample Size, ROI und CLV getrennt je Markt/Liga.
- Keine Modellfreigabe auf Basis kleiner oder zeitlich vermischter Stichproben.

## Batch E – Bedienoberfläche
- WORLDWIDE BETTING RADAR Dashboard mit Live-Center, Matchdetails, Quotenvergleich, Prognose-Radar, Team-/Ligaansichten.
- Teamlogos in Live-Spielen, anstehenden Spielen, Ergebnissen, Tabellen und Teamprofilen.
- Filter nach Sport, Liga, Tag, Live/Upcoming/Finished und Markt.
- Mobile-first Layout.

## Ausführungsregel
Die fünf Batches in einer abgestimmten Floot-Arbeitsphase umsetzen. Erst nach Batch A die Adapter testen; danach B/C; Modell- und Dashboard-Freigabe erst nach QA. Keine unnötigen separaten Floot-Besuche. Keine Secrets in Code committen.
````

## File: WBR_FLOOT_PACKAGE/05_QA_ACCEPTANCE.md
````markdown
# WBR QA- und Abnahmekriterien

## Quellen
- Jeder Provider zeigt HTTP-Status, Abrufzeit, Latenz, letzte erfolgreiche Antwort und bekannte Quoten-/Rate-Limit-Informationen.
- Fehlende oder ausgefallene Quelle erzeugt einen sichtbaren Status, nicht stillen Fallback auf alte Live-Daten.
- Live-Daten älter als konfigurierte Schwelle werden als STALE markiert.

## Datenqualität
- Saisonfilter: Fußball 2026/27; keine älteren Spielzeiten im aktuellen Trainingssatz.
- Keine Duplikate nach canonical match ID; ungeklärte Cross-Provider-Zuordnungen bleiben getrennt.
- Score-/Statuskonflikte werden markiert und nicht stillschweigend überschrieben.
- HT, FT, Minute, xG, Schüsse, Karten und Ecken werden nur angezeigt, wenn geliefert; fehlend = null.
- Kickoff-Zeiten mit korrektem UTC-Offset; Sommerzeit-Fehler sichtbar flaggen.

## Quoten
- Jede Quote mit Buchmacher, Markt, Linie, Periode, Zeitstempel und Live/Pre-match-Kennzeichen.
- Opening/Closing nur mit belegter Definition.
- Margen korrekt aus einer vollständigen Marktquote berechnet; keine falschen Vergleiche bei unterschiedlichen Märkten.
- Bet%/Money% nur bei direkter Quelle; sonst „nicht verfügbar“.

## Teamlogos
- Teamzuordnung über Provider-Team-ID, nicht nur Namen.
- Keine falschen Logos bei Namensgleichheit oder Alias-Konflikten.
- Fallback mit Initialen bei fehlendem Logo.
- Logo-URL und Herkunft dokumentiert; Rechte-/Attributionsprüfung vor öffentlicher kommerzieller Nutzung.

## Modellgüte
- Brier, LogLoss und Kalibrierung mit Stichprobengröße und Zeitraum anzeigen.
- Chronologischer Walk-forward ohne Leakage.
- CLV nur bei gespeicherter Empfehlungsquote und belegter Closing-Quote.
- ROI/Hitrate nicht ohne abgeschlossene, nachvollziehbare Ergebnisdaten veröffentlichen.

## Go-live Gate
Kein Go-live, solange kritische Tests für Secrets, Datenzuordnung, Zeitstempel, Dubletten, Stale-Markierung und Quellenlizenzen fehlschlagen.
````

## File: WBR_FLOOT_PACKAGE/06_TEAM_LOGOS.md
````markdown
# Teamlogo-Integration

## Ziel
Echte Vereinswappen wie in professionellen Livescore-Anwendungen neben Teamnamen anzeigen: Live, Upcoming, Finished, Tabellen, Matchdetails und Teamprofile.

## Zuordnungsregeln
- Kanonische WBR-Team-ID als interne Identität.
- Provider-Team-IDs in getrennten Namespaces speichern; niemals IDs unterschiedlicher Provider gleichsetzen.
- Logo-Zuordnung primär über stabile Provider-Team-ID, nicht nur über den sichtbaren Namen.
- Namen-Aliase helfen bei der Kandidatensuche; mehrdeutige Matches benötigen manuelle Bestätigung.
- Fehlt ein gültiges Logo, Initialen-Kreis als Fallback verwenden. Nie ein geratenes Wappen anzeigen.

## Quellen
- API-Football/API-Sports: Teamdatensätze enthalten ID und Logo-URL; Team-Endpunkt und Medien-URL nur mit vorhandener Provider-ID verwenden.
- football-data.org: Teamobjekte können `crest` enthalten; nur für deren eigene Team-IDs verwenden.
- TipsAudit: im geprüften Predictions-Payload keine belastbare Team-ID-/Logo-Verknüpfung; nicht als Logoquelle nutzen.

## Team-Stammdatenfelder
`team_id`, `team_name`, `provider_ids`, `logo_url`, `logo_source`, `logo_checked_at`, `logo_rights_note`, `logo_status`.

## UI-Regeln
- Bildgröße etwa 28–36 px, `object-fit: contain`, nicht verzerren oder umfärben.
- Auf Matchkarten Heim- und Auswärtslogo mit Teamnamen und Ergebnis/Spielstand zeigen.
- In Tabellen kompakte Logos vor Teamnamen.
- Bei Ladefehlern sofort Fallback auf Initialen; Layout darf nicht springen.

## Rechte und Betrieb
- Provider-Logo-URLs bedeuten nicht automatisch eine kommerzielle Lizenz.
- Vor öffentlicher oder kommerzieller Nutzung Nutzungsbedingungen und Club-/Liga-Rechte prüfen.
- Logos nur im Identifikationskontext des jeweiligen Teams nutzen; keine Logo-Datenbank weiterverkaufen.
- Logos cachen und nicht bei jedem Live-Poll erneut abfragen.

## QA
- Stichprobe aus allen Wettbewerben prüfen.
- Fehlzuordnungen, fehlende Logos, defekte URLs und Abdeckungsquote protokollieren.
- Kein Go-live bei ungeklärter Teamzuordnung oder unklarer Nutzungsberechtigung.
````

## File: WBR_FLOOT_PACKAGE/README.md
````markdown
# WORLDWIDE BETTING RADAR – Floot-Übergabepaket

Stand: 24.11.2026

## Zweck
Dieses Verzeichnis ist die zentrale technische Übergabe für den späteren gebündelten Einbau in Floot. Es enthält Datenverträge, Quellenstatus, Integrationsreihenfolge und Abnahmekriterien. Es ist noch kein produktiver Floot-Import.

## Grundregeln
- Saisonfilter strikt: Fußball 2026/27; andere Sportarten nur Kalenderjahr 2026, sofern der Wettbewerb kalenderjährig geführt wird.
- Keine älteren Spielzeiten in den aktuellen Trainingsdatensatz mischen.
- Keine erfundenen Quoten, Bet%-/Money%-Werte, Aufstellungen, xG-Werte oder Prognosegüten.
- Rohdaten unverändert und append-only archivieren; Normalisierung separat.
- Zeitstempel immer mit UTC-Offset speichern; Originalzeit und Zeitzonenannahme erhalten.
- Provider-Team-IDs getrennt halten; Namen allein sind kein sicherer Join-Key.
- API-Keys nur in Floot Secrets/Environment Variables, niemals im Frontend, in GitHub-Dateien oder in Chatnachrichten.
- Kein kostenpflichtiger Tarif, Hosting, Datenbank, Deployment oder Veröffentlichung ohne ausdrückliche Freigabe.

## Paketinhalt
- `01_ARCHITECTURE.md` – Zielarchitektur und Module
- `02_DATA_CONTRACT.md` – kanonisches Match-/Odds-/Team-Schema
- `03_SOURCE_REGISTER.csv` – Quellenstatus, Nutzen und Grenzen
- `04_FLOOT_BATCH_PLAN.md` – gebündelte Implementierungsreihenfolge
- `05_QA_ACCEPTANCE.md` – Tests und Abnahmekriterien
- `06_TEAM_LOGOS.md` – Team-ID- und Logo-Integration

## Bereits außerhalb Floot vorhanden
- Mobiler TipsAudit Collector: `../tipsaudit/index.html`
- GitHub Actions Collector: `../.github/workflows/wbr-tipsaudit.yml`
- Collector-Skript: `../tools/tipsaudit_collect.py`
- Logo-Plan: `../tipsaudit/TEAM_LOGOS_PLAN.md`

## Noch nicht erledigt
- GitHub Actions Workflow-Lauf und Snapshot-Archivierung müssen verifiziert werden.
- Der Collector im Android-Browser wurde vom Nutzer erfolgreich geöffnet; ein Abruf wurde lokal gespeichert.
- Provider-Keys PitchAPI, OpenFoot und PuntersEdge sind erstellt, aber noch nicht in Floot verbunden.
- Noch keine vollständige aktuelle Saison-Datenlieferung aller 75 Open-Matchday-Wettbewerbe heruntergeladen.
- Noch kein produktiver Floot-Import, keine Live-Quotenabdeckung aller Buchmacher bestätigt.
- Noch keine Teamlogo-Abdeckung für alle WBR-Wettbewerbe gemessen.

## Release-Regel
Floot-Einbau erst starten, wenn Datenverträge, Quellenlimits, Schlüsselverwaltung und Testfälle in einem gemeinsamen Batch umgesetzt werden können. Vorher kein ständiges Ein- und Ausloggen in Floot.
````

## File: AGENTS.md
````markdown
# WBR Agent Rules

Before every task, read `REPO_MAP.md` and every applicable `.agents/skills/*/SKILL.md`.
Inspect the current implementation, imports, callers, tests, and existing helpers before editing.
Reproduce the root cause; never make blind guesses or duplicate existing services.
Keep changes within the smallest verified scope. Do not redesign the UI, delete/truncate historical data, hide records, or introduce paid APIs without explicit approval.
Do not use TinyFish in WBR work.
For independent upstream calls use bounded timeouts and `Promise.allSettled`; protect polling, caches, and memory.
Before committing, check syntax, imports, balanced delimiters, focused tests, and build/type checks when available.
Combine related work into one cohesive commit per repository; do not create many tiny commits. Do not wait for external GitHub Action logs to finish local verification.
Never claim tests, integrations, or Render deployment succeeded without direct evidence.
````

## File: index.html
````html
<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Gibmalwasaus Studio | Dein Style. Deine Welt.</title>
<meta name="description" content="Kreative T-Shirts, QR-Code-Shirts, Handyhüllen und personalisierte 3D-Produkte.">
<style>
:root{--bg:#10101b;--card:#1c1b2b;--white:#fff;--muted:#b9b7ca;--pink:#ff4fa3;--orange:#ff9b45;--blue:#6b7cff}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--white);font-family:Arial,sans-serif}
header{display:flex;justify-content:space-between;align-items:center;padding:22px 7%;border-bottom:1px solid #ffffff18}
.logo{font-size:23px;font-weight:900;letter-spacing:-1px}
.logo span{color:var(--pink)}
nav a{color:white;text-decoration:none;margin-left:24px;font-size:14px}
.hero{padding:95px 7% 85px;display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center;background:radial-gradient(ellipse at 80% 40%,#6333a044,transparent 55%)}
.tag{color:#ff9cc9;font-size:13px;font-weight:bold;letter-spacing:2px;text-transform:uppercase}
h1{font-size:clamp(44px,7vw,78px);line-height:1.02;letter-spacing:-4px;margin:20px 0}
h1 span{background:linear-gradient(90deg,var(--pink),var(--orange));-webkit-background-clip:text;color:transparent}
.hero p{font-size:18px;line-height:1.7;color:var(--muted);max-width:560px}
.btn{display:inline-block;background:linear-gradient(100deg,var(--pink),var(--orange));padding:15px 25px;border-radius:30px;color:#15121d;text-decoration:none;font-weight:bold;margin-top:18px}
.visual{min-height:330px;border-radius:30px;background:linear-gradient(145deg,#29244c,#171725);display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}
.shirt{width:210px;height:230px;background:linear-gradient(140deg,#f8f4ff,#c9c6dc);clip-path:polygon(25% 0,40% 8%,60% 8%,75% 0,100% 20%,84% 43%,74% 34%,74% 100%,26% 100%,26% 34%,16% 43%,0 20%);filter:drop-shadow(0 20px 20px #0008);display:flex;align-items:center;justify-content:center}
.shirt strong{color:#211b38;font-size:22px;transform:rotate(-5deg)}
.qr{position:absolute;right:13%;bottom:18%;width:75px;height:75px;background:repeating-conic-gradient(#111 0 25%,#fff 0 50%) 0/12px 12px;border:7px solid white;border-radius:5px}
section{padding:75px 7%}
.section-title{text-align:center;font-size:38px;margin:0 0 14px;letter-spacing:-1px}
.sub{text-align:center;color:var(--muted);margin:0 auto 40px;max-width:600px;line-height:1.6}
.steps,.products{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.card{background:var(--card);padding:28px;border:1px solid #ffffff12;border-radius:20px}
.number{font-size:30px;color:var(--pink);font-weight:900}
.card h3{font-size:21px;margin:15px 0 10px}
.card p{color:var(--muted);line-height:1.6;margin:0}
.product-icon{font-size:42px;margin-bottom:15px}
.product-card{background:linear-gradient(145deg,#24213a,#191827);padding:28px;border-radius:22px;border:1px solid #ffffff15}
.product-card h3{margin:10px 0}
.product-card p{color:var(--muted);line-height:1.6}
.banner{margin:10px 7% 75px;padding:55px 25px;text-align:center;border-radius:28px;background:linear-gradient(110deg,#7735a9,#e34b91,#f58a48)}
.banner h2{font-size:clamp(30px,5vw,48px);margin:0 0 12px}
.banner p{line-height:1.6}
.banner a{display:inline-block;background:white;color:#25152d;text-decoration:none;font-weight:bold;padding:14px 24px;border-radius:30px;margin-top:12px}
footer{padding:30px 7%;border-top:1px solid #ffffff18;color:var(--muted);display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;font-size:13px}
@media(max-width:750px){header{padding:18px 5%;align-items:flex-start;gap:15px;flex-direction:column}nav a{margin:0 16px 0 0}.hero{grid-template-columns:1fr;padding:65px 6%}.visual{min-height:270px}section{padding:60px 6%}.steps,.products{grid-template-columns:1fr}.banner{margin:0 6% 55px}h1{letter-spacing:-2px}}
</style>
</head>
<body>
<header>
  <div class="logo">Gibmalwasaus<span> Studio.</span></div>
  <nav>
    <a href="#ideen">Unsere Ideen</a>
    <a href="#qr">QR-Shirts</a>
    <a href="#kontakt">Kontakt</a>
  </nav>
</header>

<main>
<section class="hero">
  <div>
    <div class="tag">Kreativität ohne Grenzen</div>
    <h1>Dein Style.<br><span>Deine Welt.</span></h1>
    <p>Mehr als nur Produkte. Entdecke kreative Designs, personalisierte T-Shirts, besondere Handyhüllen und Ideen, die deinen eigenen Stil zeigen.</p>
    <a class="btn" href="#ideen">Entdecke unsere Ideen ↗</a>
  </div>
  <div class="visual">
    <div class="shirt"><strong>GIBMAL<br>WASAUS</strong></div>
    <div class="qr"></div>
  </div>
</section>

<section id="qr">
  <h2 class="section-title">Ein Scan. Deine Welt.</h2>
  <p class="sub">Ein T-Shirt, das mehr kann: Unsere QR-Shirt-Idee verbindet deinen Style mit einer persönlichen Profilseite.</p>
  <div class="steps">
    <div class="card"><div class="number">01</div><h3>Dein Profil</h3><p>Du gestaltest eine persönliche Seite und entscheidest selbst, welche Informationen sichtbar sind.</p></div>
    <div class="card"><div class="number">02</div><h3>Dein QR-Shirt</h3><p>Dein persönlicher QR-Code kommt auf dein T-Shirt und führt zu deiner Profilseite.</p></div>
    <div class="card"><div class="number">03</div><h3>Ein Scan genügt</h3><p>Andere scannen den Code und entdecken die Inhalte, die du freigegeben hast.</p></div>
  </div>
</section>

<section id="ideen">
  <h2 class="section-title">Was wir vorhaben</h2>
  <p class="sub">Kreative Produkte und individuelle Designs – alles unter einer Marke.</p>
  <div class="products">
    <div class="product-card"><div class="product-icon">👕</div><h3>Custom T-Shirts</h3><p>Individuelle Motive, kreative Prints und QR-Code-Shirt-Konzepte.</p></div>
    <div class="product-card"><div class="product-icon">📱</div><h3>Handyhüllen</h3><p>Persönliche Designs und besondere Motive für dein Smartphone.</p></div>
    <div class="product-card"><div class="product-icon">🧩</div><h3>3D & Personalisiert</h3><p>Kreative Ideen und individuelle Produkte aus dem 3D-Druck.</p></div>
  </div>
</section>

<div class="banner" id="kontakt">
  <h2>Mach deinen Style sichtbar.</h2>
  <p>Gibmalwasaus Studio – eine Marke voller Ideen.</p>
  <a href="#ideen">Unsere Ideen entdecken</a>
</div>
</main>

<footer>
  <strong>Gibmalwasaus Studio © 2026</strong>
  <span>Eine kreative Idee. Viele Möglichkeiten.</span>
</footer>
</body>
</html>
````

## File: README.md
````markdown
# gibmalwasaus
````

## File: render.yaml
````yaml
services:
  - type: web
    name: wbr-backend
    runtime: python
    plan: free
    region: frankfurt
    rootDir: wbr/backend
    buildCommand: pip install -r requirements.txt
    startCommand: python app.py
    healthCheckPath: /health
    autoDeploy: true
````
