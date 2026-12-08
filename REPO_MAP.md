# WBR Frankfurt Backend Repository Map

Initial verified map (generated from the repository tree on 2026-12-08). The workflow refreshes this file as a compressed Markdown repository snapshot after pushes to `wbr-deploy`.

## Main areas
- `wbr/backend/app.py` — Python standard-library HTTP server, provider sync orchestration, canonical match persistence, and read-only pagination.
- `wbr/backend/wbr_backend_modules.zip` — bundled backend modules extracted at startup into the backend runtime directory.
- `wbr/backend/requirements.txt` — runtime dependency declaration (currently standard-library only).
- `README.md` — repository setup and project notes.

## Verified engineering notes
- Canonical match reads use a 30-second in-process cache.
- Supabase list writes use immutable chunks and publish the manifest last; preserve this atomicity.
- Sync jobs are deduplicated while one job is active and execute in a background thread.
- Upstream HTTP helper currently uses an 8-second timeout; do not globally shorten it without measuring provider reliability and sync completeness.
- Read-only pagination must never truncate the underlying durable arrays.
