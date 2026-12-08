# Realtime API Handler

- Use documented/free endpoints where possible; never claim an adapter is live without a successful test.
- Apply bounded timeouts (normally 4–5 seconds for optional upstreams), rate-limit protection, and retry backoff.
- Use `Promise.allSettled` for independent providers so one failure does not block the rest.
- Deduplicate in-flight calls and avoid duplicate polling across components.
- Validate response shape, normalize timestamps/identities, and record provider-specific errors.
- Never fabricate fixtures, odds, injuries, or bookmaker prices; never expose API keys.
