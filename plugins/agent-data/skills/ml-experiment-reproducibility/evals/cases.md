# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: heldout evaluation isolated. **Status: Not Run.**
- Case 2: negative: future label feature detected. **Status: Not Run.**
- Case 3: multiple retries on holdout invalidate final claim. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
