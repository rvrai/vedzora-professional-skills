# Evaluation scenarios (behavioral evaluation pending)

Positive: A synthetic appointment suite creates two fictional clinics and patient IDs, with a distinct run tag and no real contact data. Teardown removes only that run's records, leaves other test tenant intact.

Required evidence: Fixture schema/seed, authorized environment and role, verified isolation/counts, safe cleanup and repeatability evidence.

Negative: Use copied patient dump; cleanup query deletes all organizations; seeded shared record masks authorization fault.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.
