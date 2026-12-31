# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: confirmed quality drop alerts with model version. **Status: Not Run.**
- Case 2: negative: low sample slice is flagged insufficient data, not falsely green. **Status: Not Run.**
- Case 3: no label -> no accuracy claim. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
