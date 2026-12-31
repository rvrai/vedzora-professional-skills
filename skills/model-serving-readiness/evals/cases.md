# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: bounded synthetic requests meet contract. **Status: Not Run.**
- Case 2: negative: input exceeds limit or artifact digest mismatches -> refuse. **Status: Not Run.**
- Case 3: OOM -> explicit failure and no fallback. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
