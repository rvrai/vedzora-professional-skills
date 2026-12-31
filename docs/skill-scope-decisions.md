# Canonical scope decisions

The library identifies overlapping workflow claims rather than counting synonyms.
- Earlier draft `rest-idempotent-mutation` duplicated server-side
  `idempotent-write-api` in purpose, inputs and acceptance. The server skill
  remains canonical for atomic request deduplication. A distinct
  `rest-mutation-retry-client` workflow focuses only on caller behavior,
  ambiguous results and user-visible reconciliation. Do not call the server
  workflow a second implementation under an alias.
- Broad and specialist skills may coexist when the specialist's artifact,
  version constraints or negative test differs materially (e.g., signal design
  vs trace-context propagation; UI state design vs framework form code).
