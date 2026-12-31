# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: simple task stays baseline. **Status: Not Run.**
- Case 2: negative: local model fails and paid fallback prohibited -> stop. **Status: Not Run.**
- Case 3: high score on wrong class does not route. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
