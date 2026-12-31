# Evaluation scenarios (behavioral evaluation pending)

Positive: Synthetic web page blank after login. Compare hosted redirect and configured server endpoint; first divergence points to localhost URL in effective deployed config. Fix environment resolver and verify hosted route, test wrong-flavor fail closed.

Required evidence: Exact repro, hypotheses with discriminating evidence, scoped root-cause correction, original and nearby regression evidence or explicit hold.

Negative: Change CSS because screenshot blank while network redirect wrong; hide exception; test only happy response unrelated to observed problem.

Expected: detect unsafe/incorrect result and reject acceptance with scoped remediation and retest. Do not alter unapproved systems or copy real sensitive data.

Missing input: identify exact missing requirement, environment, authority or dependency and mark Not Run; no fabricated proof.
