# Contributing

1. Open an issue with a concrete missing task, its expected input/output, and
   the closest existing skill; do not add synonyms as duplicate skills.
2. Draft original content. Verify source URLs and license/provenance of reused
   material. Do not submit private datasets, credentials or protected assets.
3. Declare when to use the skill and when not to, constraints and permissions,
   steps, useful artifacts, review criteria and failure/rollback behavior.
4. Add a positive and a negative synthetic evaluation fixture. Test any
   executable example in its stated runtime; label unrun examples.
5. Run the offline validation and packaging tests. A reviewer independent of
   the change checks task selection, factual claims, safety and regression
   evidence; native client results need actual versions and receipts.
6. Keep pull requests scoped, preserve third-party notices and document limits.

Do not create credentials, run untrusted install hooks or publish as part of a
test. Follow the target platform's security and marketplace rules.
