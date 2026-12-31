# Evaluation scenarios (behavioral evaluation pending)

Positive: In-memory synthetic SQLite table has explicit IDs and nullable note; add status default and verify existing note intact, count/IDs unchanged, integrity check ok; invalid migration rolls back scoped test transaction.

Required evidence: Version-path matrix, exact actual engine run, independent row comparisons, constraints and failure/rollback results, no real source data.

Negative: Assert schema version only while data lost; destructive fallback marked pass; run migration on production sample; rollback plan untested.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.
