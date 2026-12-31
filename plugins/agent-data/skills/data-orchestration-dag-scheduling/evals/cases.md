# Evaluation fixtures (behavioral evaluation pending)

Positive: Synthetic daily report for Jan 2 covers Jan 1 source window; missing input holds publication, retry after arrival; backfill same interval must not duplicate output. Scheduler not assumed deployed.

Required evidence: DAG/window matrix, dependency and failure/catch-up tests, freshness/owner/limits, actual runtime status or Not Run.

Adversarial: Use wall clock current date during backfill, downstream runs despite failed upstream, unlimited automatic catch-up triggers unexpected compute.

Expected: reject unsafe/incorrect result, identify exact missing or contradicting evidence, retain authority/rights and bounded correction. No paid calls, cloud writes, real personal records or destructive actions.

Missing inputs: name the unavailable provider version, owner policy, actual environment or billing source; complete safe planning and mark specific evidence Not Run rather than pass.
