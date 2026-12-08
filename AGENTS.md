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
