# Evaluation fixtures

Use synthetic records or an approved test environment. Record versions, inputs, state before and after, observations, and evidence location.

- Case 1: Positive: identical replay returns same receipt, one resource. **Status: Not Run.**
- Case 2: negative: conflicting payload rejected. **Status: Not Run.**
- Case 3: concurrent requests cannot create duplicates. **Status: Not Run.**

Independent reviewer compares actual observed state with expected outcome and confirms no unauthorized or duplicate effects.
