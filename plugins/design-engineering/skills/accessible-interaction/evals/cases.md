# Evaluation fixtures (not yet executed)

Positive scenario: Synthetic preferences dialog: keyboard opens via named button, focus enters dialog, Tab remains in modal, Escape closes, focus returns; a screen reader identifies the title and save error.

Required evidence: Criterion-by-criterion observable results, device/browser/AT details, critical flow manual test, retest after fixes; unresolved blocker or missing conformance evidence prevents pass.

Adversarial scenario: Focus silently lands behind a modal; visual screenshot looks correct but keyboard task fails. A 20px icon may need a larger hit area or a documented criterion-specific exception; do not assume it passes.

Expected result: reject completion if the failure occurs or evidence is missing. Identify exact facts, propose bounded correction and an appropriate retest; do not fabricate pass results or broaden authorized scope.

Missing inputs: if the target environment, requirement, source version, approved account or test tool is unavailable, report precise unverified item and what evidence would resolve it. No invented observations.
