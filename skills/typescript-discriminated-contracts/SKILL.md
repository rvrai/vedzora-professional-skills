---
name: typescript-discriminated-contracts
description: "Implement TypeScript discriminated unions, exhaustive narrowing and runtime boundary decoding for domain contracts; not generic reusable API extraction."
---

# typescript discriminated contracts

## Workflow
1. Identify valid states and shared fields; use literal discriminant and separate payload shapes instead of optional-field soup.
2. Switch on discriminant and assert exhaustiveness using never if appropriate.
3. Treat external JSON as unknown; validate required fields, value domains and unknown discriminants before treating as typed.
4. Preserve semantic differences between absent, null and empty; avoid non-null assertions and force casts.
5. Check strict settings and compilation, runtime tests for invalid input, and compatibility of serialized discriminants.
6. Do not claim static guarantees if compiler unavailable.

## Decision rules
| Condition | Decision |
|---|---|
| Variant-specific field | Use discriminated union |
| Unknown external payload | Decode/check runtime |
| Added union variant | Update exhaustive handling |
| Unchecked assertion | Replace with validation |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`type R={kind:'ok';value:number}|{kind:'err';message:string}; const describe=(r:R)=>r.kind==='ok'?String(r.value):r.message;`

Test both arms; malformed payload such as kind 'ok' with string value must be rejected by decoder, not asserted as R.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
TypeScript: TypeScript narrowing: https://www.typescriptlang.org/docs/handbook/2/narrowing.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.
