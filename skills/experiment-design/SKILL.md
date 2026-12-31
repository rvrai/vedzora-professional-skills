---
name: experiment-design
description: "Design a proportionate product experiment or feasibility test with defined metrics and stopping rules; not clinical trials or unapproved production exposure."
---

# experiment design

## Outcome
Define hypothesis, comparison, population, units, measurement window, guardrails and decision threshold before collecting results.

## Workflow
1. Describe risk being tested and why observation, prototype or controlled comparison fits.
2. For A/B, use assignment unit, inclusion criteria, randomization method, contamination controls and baseline; choose sample size through justified uncertainty analysis, not invented rule.
3. Set primary metric, guardrails and window before launch; prevent optional stopping and post-hoc metric switches.
4. Plan missing data, instrumentation and analysis; preserve negative results.
5. Use synthetic/staging for harmful or privacy-sensitive cases; require owner approval before live experiment.
6. State whether evidence supports causation or correlation.

## Decision rules
| Condition | Decision |
|---|---|
| No reliable baseline | Instrument and pilot first |
| Small sample | Qualitative feasibility, no broad causal claim |
| Harm/privacy concern | Stop live test; use safe proxy |
| Guardrail breached | Pause and review |

## Role guidance
Junior: assemble protocol and data dictionary. Mid: implement test plan. Senior: challenge randomization and bias. Lead: approve scope, exposure and stop rules. Independent reviewer: reproduce calculation and look for p-hacking.

## Verification and evaluation
- Positive synthetic fixture: Synthetic: compare two mock checkout forms with simulated users; measure completed tasks plus validation errors; report uncertainty.
- Negative fixture: Reject declaring a winner after one convenient data peek or changing target metric after seeing results.
- Verify the actual output against the requested scope, traceability and decision rules; distinguish hypothetical tests from run evidence. Do not mark unverified work complete.

## Reference and limits
NIST/SEMATECH Engineering Statistics Handbook, design of experiments (living resource): https://itl.nist.gov/div898/handbook/pri/section1/pri11.htm

Reference checked 2026-12-31. This skill is original operational guidance informed by the linked source, not a reproduction, certification, or endorsement. Recheck live policy, service behavior and authoritative versions when consequential.
