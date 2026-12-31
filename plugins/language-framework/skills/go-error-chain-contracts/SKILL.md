---
name: go-error-chain-contracts
description: "Implement idiomatic Go error wrapping, sentinel matching and typed error handling without losing cause."
---

# go error chain contracts

## Workflow
1. Inspect public error contract and whether existing callers rely on errors.Is/As.
2. Return errors explicitly; add useful operation context with fmt.Errorf %w when exposing cause is intended, not blanket wrapping implementation detail.
3. Handle sentinel via errors.Is, typed via errors.As; preserve nil interface pitfalls and distinguish user-safe from internal diagnostic text.
4. Avoid panics for routine failure and leaking sensitive args.
5. For aggregated errors confirm target Go version and semantics.
6. Tests validate chain identity/type, nil-success and boundary translation; not exact message unless public contract.

## Decision rules
| Condition | Decision |
|---|---|
| Cause is caller-visible contract | %w wrapper |
| Internal implementation detail | Translate to stable domain error |
| Sentinel comparison | errors.Is |
| Typed detail | errors.As |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
`base:=errors.New("missing"); wrapped:=fmt.Errorf("lookup: %w",base); errors.Is(wrapped,base)` is true.

Check wrapped vs unrelated sentinel, nil success. Negative: %v instead of %w hides cause when contract requires matching.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Go: Go 1.13 error wrapping: https://go.dev/blog/go1.13-errors ; https://pkg.go.dev/errors

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.
