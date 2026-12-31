# Evaluation scenarios (behavioral evaluation pending)

Positive: Synthetic booking endpoint calls actual local repository transaction; two controlled requests with same slot result in one stored appointment and one rejected response; dependency failure leaves no partial write.

Required evidence: Component/version topology and isolation guard, actual interface/side-effect result, negative and recovery cases with teardown evidence.

Negative: Only service mock exercised and falsely claims DB integration; dirty shared fixtures leak prior state; test asserts 200 without authoritative stored effect.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.
