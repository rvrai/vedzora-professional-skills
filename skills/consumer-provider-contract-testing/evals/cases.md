# Evaluation scenarios (behavioral evaluation pending)

Positive: Synthetic UI reads invoice ID and amount. Consumer expects integer cents and a 404 error format; provider returns string amount in candidate version, verification fails even though mock returns integer.

Required evidence: Versioned contract artifact, exact two-sided verification results, incompatible negative fixture, unresolved compatibility and deployment scope.

Negative: Testing consumer against fake provider only; validating JSON schema but not actual handler; pending verification treated as release-safe.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.
