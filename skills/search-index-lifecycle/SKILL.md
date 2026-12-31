---
name: search-index-lifecycle
description: "Use when designing application search indexes for mutable records, lexical ranking, filters, synchronization and zero-downtime reindexing; not generative retrieval or SEO."
---

# Search Index Lifecycle

## Purpose and inputs
Inputs: record source, field/search mappings, tokenizer, filters/authorization, freshness SLA, query load and rebuild plan.

## Execution
1. Define source identity, field mappings, searchable/filterable fields and scoped authorization. Index stable IDs/version; never assume search index replaces authoritative access check.
2. Choose full build plus incremental updates, sequencing/deletion semantics, and refresh delay. Persist sync checkpoints and reconcile stale or missing records.
3. Tune relevance using labeled queries, exact terms and typo cases; preserve deterministic filters/sorting and pagination semantics as index changes.
4. Build replacement index separately, compare counts, sample document versions and latency, then atomically switch supported alias. Keep prior index only within retention/cost constraints.
5. Test delete propagation, update ordering, old schema incompatibility, authorized zero-result and rollback.

## Responsibilities and review
Search engineer owns index/version; senior reviews alias cutover; security reviewer ensures scoped retrieval.

## Example
Sample catalog rebuild uses index v2, verifies deletions and filters, then switches alias; unknown stale index is never silently used on access revocation.

## Failure cases
Positive: top result and filters correct; negative: deleted/forbidden record absent within SLA; failed validation preserves old alias.

## Official references and constraints
https://www.elastic.co/guide/en/elasticsearch/reference/current/indices-aliases.html
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.
