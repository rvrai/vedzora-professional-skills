# Evaluation fixtures

Use synthetic records or an approved test environment. Record versions, inputs, state before and after, observations, and evidence location.

- Case 1: Positive: unary request follows deadline and typed response. **Status: Not Run.**
- Case 2: negative: expired deadline cancels downstream. **Status: Not Run.**
- Case 3: unknown mutation outcome not replayed automatically. **Status: Not Run.**

Independent reviewer compares actual observed state with expected outcome and confirms no unauthorized or duplicate effects.
