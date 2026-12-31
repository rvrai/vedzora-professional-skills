# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: approved test form confirms correct result. **Status: Not Run.**
- Case 2: negative: wrong account or changed terms stops. **Status: Not Run.**
- Case 3: timeout after submission reconciled before any retry. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
