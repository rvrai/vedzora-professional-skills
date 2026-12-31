# Evaluation fixtures (not yet executed)

Positive scenario: Synthetic booking form: two columns become one as content no longer fits; the save button stays in logical order; a long branch label wraps instead of hiding; at high zoom the user can still submit.

Required evidence: Viewport and content matrix with screenshots; no unjustified content loss or overlap; keyboard order/zoom verified; exceptions localized and documented.

Adversarial scenario: A horizontal scrollbar wraps the entire page because a decorative card has a 900px minimum; an exception for a data table does not justify horizontal scrolling of navigation and form fields.

Expected result: reject completion if the failure occurs or evidence is missing. Identify exact facts, propose bounded correction and an appropriate retest; do not fabricate pass results or broaden authorized scope.

Missing inputs: if the target environment, requirement, source version, approved account or test tool is unavailable, report precise unverified item and what evidence would resolve it. No invented observations.
