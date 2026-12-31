# Evaluation fixtures (not yet executed)

Positive scenario: A synthetic order-status event signed by the configured fake provider is processed once. Identical re-delivery receives documented acknowledgment but no second side effect. Edited body or expired signed event is refused.

Required evidence: Provider scheme/version and safe key handling description, valid/invalid/freshness/duplicate/rotation fixture results, durable side-effect count, failure/retry evidence.

Adversarial scenario: Parsing/re-serializing before raw-byte verification; failure fallback accepts unsigned request; correct signature treated as permission to update any tenant; dedupe in volatile memory loses history on restart.

Expected result: reject completion if failure occurs or evidence is missing; cite specific evidence and bounded correction. No real customer data, real secrets, unapproved target, invasive scans, or fabricated results.

Missing input: identify unavailable target, policy, actual role, provider version or environment; mark precise control Not Run rather than pass.
