---
name: redis-cache-correctness
description: "Use when designing Redis or distributed application caches, cache-aside/write-through invalidation, stale-read limits and stampede prevention; not HTTP cache headers."
---

# Redis Cache Correctness

## Purpose and inputs
Inputs: authoritative datastore, cache key grain, scope, version, freshness SLO, failure mode and TTL policy.

## Execution
1. Declare authoritative source and acceptable staleness per field. Key by tenant/actor entitlement where needed, version and query parameters; never cache sensitive shared responses indiscriminately.
2. Pick invalidation/versioning strategy and define database commit-to-cache race. Use version-aware updates or deliberate bounded staleness rather than assuming delete-after-write is atomic.
3. Define TTL, jitter, eviction behavior, backpressure and single-flight/lease for expensive recomputation. Fail to authorized source or explicit unavailable state, not stale data presented as current.
4. Model cache outage, invalidation loss and client reconnect. Ensure safety-critical decisions read authoritative data if freshness cannot be proven.
5. Measure external observable correctness on concurrent readers/writers, tenant mismatch, missing invalidation and expiration; track hit rate separately.

## Responsibilities and review
Senior owns freshness policy and source of truth; reviewer reproduces stale refill and scope mismatch.

## Example
Sample price display permits 30s staleness, but order creation validates live source. Old refill cannot overwrite newer version when version fencing is required.

## Failure cases
Positive: read after version change returns current within policy; negative: cache miss/outage no cross-tenant value; stale cache can't authorize purchase.

## Official references and constraints
https://redis.io/docs/latest/develop/reference/client-side-caching/
Consult the installed provider/version's documentation before relying on feature, quota, price or behavior details. These references are not proof of actual integration.

## Review and completion gate
Produce an implementation decision, affected scope, versioned artifact, evidence and explicit limitations. Review each expected positive and negative case in [evaluation cases](evals/cases.md), verify actual observed behavior and state instead of logs or assertions alone. Use authorized synthetic fixtures or approved isolated environments. Unexecuted cases remain Not Run, not verified. No live changes, paid provisioning, secret rotation, replay or destructive effects without applicable owner authorization.
