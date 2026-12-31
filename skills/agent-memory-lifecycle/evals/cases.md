# Evaluation fixtures

Use synthetic data and mocked external services by default. Record the input and actual observed artifact/event separately from the expected result.

- Case 1: Positive: newer correction overrides old fact. **Status: Not Run.**
- Case 2: negative: request for another user's memory denied. **Status: Not Run.**
- Case 3: expired or deleted fact absent from retrieval. **Status: Not Run.**

Reviewer records client/model/version, fixture digest, actual result, pass/fail/not run and any side effects. Never execute externally consequential actions without approval.
