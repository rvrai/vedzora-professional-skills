# Evaluation fixtures (not yet executed)

Positive scenario: Synthetic search for a business called O'Connor returns the intended result using a bound parameter; invalid sort choice is rejected or mapped to a documented default; rendering a text note preserves punctuation without interpreting markup.

Required evidence: Input/sink inventory, schemas and query binding evidence, correct authorization for writes, positive edge and denied tests with returned/persisted checks and correct context encoding.

Adversarial scenario: Client limits price but backend accepts any amount; database table name built directly from request; escaping applied for wrong rendering context; extra write field changes role despite normal form not showing it.

Expected result: reject completion if failure occurs or evidence is missing; cite specific evidence and bounded correction. No real customer data, real secrets, unapproved target, invasive scans, or fabricated results.

Missing input: identify unavailable target, policy, actual role, provider version or environment; mark precise control Not Run rather than pass.
