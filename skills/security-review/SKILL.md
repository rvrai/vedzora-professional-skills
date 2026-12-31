---
name: security-review
description: "Use when performing independent scoped security review, acceptance evidence review, threat assessment or regression gate for application changes."
---

# Security Review

## Purpose and inputs
Use authorized test target and synthetic data. Independence means evidence-based review separate from implementer's claim; a specific model or scanner never guarantees security.

## Execution
1. Confirm written scope, authorized target, environment/build identity, test limits, roles and sensitive data boundaries. Do not scan or probe unapproved hosts.
2. Map trust boundaries, assets and attacker-independent failure scenarios: identity, object access, input/data, credential handling, storage, logging, deployment and dependencies.
3. Select applicable ASVS version/requirements and OWASP API risk categories; cite exact IDs from official version where available; not applicable must have reason, not generic pass.
4. Review effective source/config and approved synthetic functional/negative tests, including critical direct API permissions and real deployed behavior. No exploit development or invasive stress against real targets.
5. Record reproducible finding with exact affected path, impact, evidence, severity rationale, minimal remediation and retest. Distinguish observation, suspected issue and untested control.
6. Independently re-run fixes, check adverse cases and verify scoped release gate: hold material unresolved risk or record authorized exception; no compliance certification from tool/model verdict.

## Responsibilities
- Junior: assemble scope/evidence and reproduce benign fixtures.
- Mid: map applicable controls and document findings.
- Senior: review trust boundaries, severity and test adequacy.
- Lead: own remediation priorities and explicitly authorized risk exceptions.
- Reviewer: independent reproducibility and evidence completeness, not self-approval.

## Standards and limits
ASVS 5.0.0 https://asvs.owasp.org/downloads/ (versioned verifiable requirements); OWASP API Top 10 2023 https://api-security.owasp.org/editions/2023/en/0x11-t10/ awareness not certification; NIST SSDF 1.1 https://csrc.nist.gov/pubs/sp/800/218/final PW.7/PW.8. Specific legal or industry validation requires external applicable authority.
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
Synthetic admin-route change: source has central guard, browser hides navigation, direct API unauthorized request returns denial and no data; reviewer still checks role/tenant and mutation cases before reporting scoped pass.

## Failure cases
Scanner green but no direct API permission test; developer approves own patch with no independent evidence; a 'Claude review' label is taken as proof; authorizer tests real patient records without authorization.

## Review and completion gate
Scope/commit/environment and control evidence matrix; independent reproducible findings and retests, explicit Pass/Fail/Not Run/NA with reasoning, outstanding risk and authorized decision, no blanket security claim.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).
