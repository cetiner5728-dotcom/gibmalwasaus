# Superpowers Workflow

1. Reproduce the reported issue and identify the actual root cause before editing.
2. Read the repository map, relevant source, tests, imports, and existing helpers first.
3. Reuse existing architecture; do not duplicate services or invent provider capabilities.
4. Make the smallest cohesive change that solves the verified problem.
5. Preserve existing API contracts, historical data, and user-visible behavior unless explicitly requested.
6. Add or update focused tests; run the narrowest relevant tests and build/type checks.
7. Review the final diff for scope, regressions, secrets, and accidental generated files.
8. Group related work into one meaningful commit. Never claim a test or deployment ran without evidence.
