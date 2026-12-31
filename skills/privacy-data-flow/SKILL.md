---
name: privacy-data-flow
description: "Use when mapping personal data collection, processing, sharing, retention, access, redaction or privacy boundaries in software."
---

# Privacy Data Flow

## Purpose and inputs
Inventory necessary data only. Translate approved policy into controls; do not invent legal basis, consent, retention or regulatory compliance claims.

## Execution
1. Identify subjects, data categories, purpose, collection points and authorized roles. Separate public, sensitive and synthetic data; minimize what is accessed for this review.
2. Map storage, logs, third-party transfers, backup, analytics, export and deletion paths with owner and scope. Confirm actual deployment providers and access boundaries.
3. Check purpose/necessity, approved notices/consent or other stated basis, regional and retention constraints with policy owner; flag missing business/legal decisions rather than asserting compliance.
4. Apply least access, minimize stored fields, redact diagnostics, protect transport/storage and define approved deletion/export procedures. Separate identity mapping when needed; pseudonymization isn't anonymity.
5. Test synthetic access/export/retention/deletion workflows and denied actor/scope; examine sanitized logs and backups where authorized. Never expose personal records or delete real data to demonstrate success.
6. Record data map, open policy decisions, evidence, owners and review date; require appropriate human review for legal/clinical implications.

## Responsibilities
- Junior: inventory categories and redact fixture evidence.
- Mid: map flow and implement minimal fields/role checks.
- Senior: assess derived data/re-identification and backup/transfer risks.
- Lead: own approved lifecycle and legal/policy escalation.
- Reviewer: independently verify permitted and denied synthetic paths.

## Standards and limits
NIST Privacy Framework https://www.nist.gov/privacy-framework (risk-management framework, verify applicable version); ASVS 5.0.0 https://asvs.owasp.org/downloads/ technical controls. Applicable legal requirements depend on jurisdiction and authorized counsel/owner guidance.
Use the versioned ASVS requirements and scope applicable to the actual system; record exact requirement IDs when reviewing. Do not infer compliance from this guide.

## Example
A fictional support ticket uses contact details only for response. Analytics receives aggregate queue counts, not customer email; synthetic export limited to permitted role and scoped request. Retention duration remains pending policy approval.

## Failure cases
Debug logs store customer emails and tokens; claiming masked identifiers are anonymous; test deletes real tickets; legal compliance inferred from privacy notice.

## Review and completion gate
Data-flow map, category/purpose/owner and approved policy evidence, access and synthetic lifecycle tests, redaction outcome, open legal/policy risks.
Use only authorized scoped environments, synthetic fixtures, and sanitized evidence. Record any unrun test or unavailable evidence explicitly. See [evaluation cases](evals/cases.md).
