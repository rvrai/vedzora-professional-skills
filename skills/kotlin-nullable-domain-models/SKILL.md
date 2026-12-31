---
name: kotlin-nullable-domain-models
description: "Model Kotlin optionality and finite domain variants with null safety, sealed types and explicit validation; not broad idiom review."
---

# kotlin nullable domain models

## Workflow
1. Inspect data source contract and distinguish missing, invalid, loading, and empty.
2. Use non-null types for guaranteed invariants only; decode nullable input before domain construction.
3. Prefer safe call, Elvis with deliberate fallback, require/check only for appropriate programmer preconditions, avoid !! for uncertain runtime data.
4. Use sealed interface/class for closed variants and exhaustive when; don't combine independent booleans to represent mutually exclusive outcomes.
5. Preserve serialization and multiplatform/version compatibility.
6. Test each variant, absent and malformed inputs; avoid unverified default disguising error.

## Decision rules
| Condition | Decision |
|---|---|
| Optional valid value | Nullable type |
| Invalid external input | Explicit parse result |
| Finite mutually exclusive outcome | Sealed type |
| Unverified invariant | Do not use !! |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`sealed interface Parsed { data class Value(val n:Int):Parsed; data object Invalid:Parsed }; fun parse(s:String?):Parsed = s?.toIntOrNull()?.let { Parsed.Value(it) } ?: Parsed.Invalid` (data object requires Kotlin 1.9+).

Accept '7' as Value(7), null/'abc' Invalid. Reject converting unknown number to zero where zero is valid.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Kotlin: Kotlin null-safety: https://kotlinlang.org/docs/null-safety.html ; sealed classes: https://kotlinlang.org/docs/sealed-classes.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.
