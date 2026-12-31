# Evaluation scenarios (behavioral evaluation pending)

Positive: Synthetic modal opens via named button, focus enters, Escape closes and focus returns. Missing accessible name in disposable fixture fails test; verify visible focus manually.

Required evidence: Exact browser/version and criteria matrix, baseline/retest, positive and local negative evidence, manual/automated limitations.

Negative: Screenshot passes while keyboard focus behind overlay; scanner green with no manual check; broad suppression hides true failures.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.
