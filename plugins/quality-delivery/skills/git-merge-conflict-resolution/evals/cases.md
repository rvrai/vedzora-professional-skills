# Evaluation scenarios (behavioral evaluation pending)

Positive: Synthetic branches both change pricing function: one adds validation, other changes approved arithmetic. Correct merge retains both, tests invalid and accepted input, no conflict markers.

Required evidence: Exact local operation/ref, semantic resolution rationale, no unresolved conflicts, both-behavior regression evidence and no unauthorized push.

Negative: Select theirs everywhere losing authorization fix; stage unrelated files; trigger rebase on shared branch; clean working tree used as proof of correctness.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.
