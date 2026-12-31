# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: aggregate exact known answer. **Status: Not Run.**
- Case 2: negative: zero denominator returns unavailable. **Status: Not Run.**
- Case 3: one-to-many join amplifies rows -> fail reconciliation. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
