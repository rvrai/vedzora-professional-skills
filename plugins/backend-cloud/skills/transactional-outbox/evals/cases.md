# Evaluation fixtures

Use synthetic records or an approved test environment. Record versions, inputs, state before and after, observations, and evidence location.

- Case 1: Positive: committed order has event intent. **Status: Not Run.**
- Case 2: negative: rollback publishes none. **Status: Not Run.**
- Case 3: repeat relay event preserves one consumer business update. **Status: Not Run.**

Independent reviewer compares actual observed state with expected outcome and confirms no unauthorized or duplicate effects.
