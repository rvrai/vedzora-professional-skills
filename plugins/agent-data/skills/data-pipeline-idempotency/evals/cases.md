# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: duplicated batch is idempotent. **Status: Not Run.**
- Case 2: negative: malformed event quarantined without corrupt publish. **Status: Not Run.**
- Case 3: checkpoint not moved on partial write. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
