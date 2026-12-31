# Evaluation scenarios (behavioral evaluation pending)

Positive: Fictional local endpoint simulated in memory; compare 1 and 4 bounded workers with same data, report latency samples and errors, stop if cap exceeded. This cannot certify production capacity.

Required evidence: Authorized workload/budget, reproducible run and sample sizes, actual errors/resource data, stop limits and appropriately scoped conclusions.

Negative: Unapproved production flood; claim p99 from five requests; ignore errors or cost; compare warm optimized run to cold baseline.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.
