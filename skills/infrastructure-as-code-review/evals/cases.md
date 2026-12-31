# Evaluation fixtures

Use synthetic records or an approved test environment. Record versions, inputs, state before and after, observations, and evidence location.

- Case 1: Positive: expected sandbox plan only configured change. **Status: Not Run.**
- Case 2: negative: prod account or replacement detected -> no apply. **Status: Not Run.**
- Case 3: drift reconciled before deployment. **Status: Not Run.**

Independent reviewer compares actual observed state with expected outcome and confirms no unauthorized or duplicate effects.
