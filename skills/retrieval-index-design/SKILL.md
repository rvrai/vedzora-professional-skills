---
name: retrieval-index-design
description: "Use when designing document ingestion, chunking, embedding, metadata filters, lexical/hybrid retrieval and access-aware indexing for retrieval-augmented systems."
---

# Retrieval Index Design

## Purpose and inputs
Inputs: authorized corpus, query distribution, document structure, access policy, freshness/deletion SLA and cost/quality budget.

## Execution
1. Inventory corpus source/version, content rights and ACLs; sanitize file parsers and treat content as untrusted. Keep private and public scopes separated.
2. Choose chunk boundaries preserving semantic sections, parent document IDs and offsets. Test lexical/entity search and embeddings against representative queries before selecting hybrid ranking.
3. Persist chunk provenance, ACL scope, digest and version. Filter by authorization before delivering candidates; propagate revocation and tombstones to every cache/index.
4. Build labeled query-to-relevant-source examples across rare terms, synonyms, stale pages and ACL outcomes; measure recall@k, ranking, latency and index lag separately.
5. Version index schemas and reindex via parallel build plus validated cutover; never substitute access filtering with a prompt.

## Responsibilities and review
Data engineer owns ingestion and freshness; security reviewer tests tenant/ACL revocation; senior approves relevance and resource tradeoffs.

## Example
An internal policy index stores a source ID, section offset, version and organization; tenant B cannot retrieve tenant A's policy even if wording matches.

## Failure cases
Positive: matching authorized section top-k; negative: exact unauthorized phrase -> no candidate; deleted doc stops returning after defined SLA.

## Standards and references
Use these official references as applicable; check the installed version and actual implementation rather than treating documentation as proof:
https://www.w3.org/TR/prov-overview/

## Review and completion gate
Produce the versioned decision or artifact, redacted evidence, unresolved limitations and explicit status for every positive and negative case in [evaluation cases](evals/cases.md). A reviewer independent of the implementation checks the specific inputs, resulting state and authorization boundaries. Mark actual external or native behavior Not Run if not exercised. Never report completion based only on a formatted claim.
