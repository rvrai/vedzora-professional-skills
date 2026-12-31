# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: valid rows reconciled. **Status: Not Run.**
- Case 2: negative: conflicting duplicate ID -> quarantine. **Status: Not Run.**
- Case 3: missing measurement remains unknown rather than zero. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
