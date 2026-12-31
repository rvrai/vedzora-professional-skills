# Evaluation scenarios (behavioral evaluation pending)

Positive: Disposable synthetic local repository has main checkout plus unique review worktree branched from known commit. Change only review file and show original clean status unchanged.

Required evidence: Original status and base, unique worktree path/ref, scoped diff/test evidence and safe cleanup or explicit retained work.

Negative: Run reset --hard on user's checkout; reuse existing path/branch; force remove dirty worktree; claim isolation while editing shared branch.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.
