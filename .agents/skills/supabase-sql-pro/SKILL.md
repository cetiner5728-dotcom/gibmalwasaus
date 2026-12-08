# Supabase SQL Pro

- Inspect the live schema or checked-in migrations before writing SQL; use only verified tables and columns.
- Avoid `SELECT *` on large tables. Select required columns and page large reads.
- Filter and order on indexed columns; propose indexes only after checking existing indexes and query plans.
- Keep writes transactional and idempotent where possible. Preserve manifests, chunk ordering, and existing records.
- Never truncate, replace, or delete historical datasets as a performance shortcut.
- Respect PostgREST limits, request timeouts, and payload-size constraints; report unverified schema assumptions.
