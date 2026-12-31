---
name: vue-computed-watch-contracts
description: "Implement Vue 3 reactive state and derived values correctly using computed, refs and watchers; not broad framework-independent state management."
---

# vue computed watch contracts

## Workflow
1. Inspect Vue version, Composition/Options API style and existing component ownership.
2. Use ref/reactive for state and computed for pure derived values; use watch for explicit side effects dependent on state, not mirrored derived values.
3. Track dependencies correctly when passing/destructuring reactive data; avoid mutating props.
4. Handle async watcher cleanup and stale results using version-compatible APIs, and avoid side effects inside computed getter.
5. Verify rerenders, dependency change, cleanup and component unmount; keep state minimal and avoid introducing store for local concern.

## Decision rules
| Condition | Decision |
|---|---|
| Derived pure data | computed |
| Async effect | watch with cleanup |
| Parent state | Emit/update binding rather than prop mutation |
| State tool unnecessary | Keep local |

## Delivery and role review
- Deliver scoped change, version/compatibility assumption, synthetic test cases, observed outputs, and unresolved limits.
- Junior: identify exact language/runtime and reproduce. Mid: implement smallest compatible behavior and tests. Senior: challenge edge cases, concurrency/ownership and API contracts. Lead: approve changes in public contracts and permission-sensitive integration. Independent reviewer: compare actual behavior evidence with specified acceptance conditions.

## Original synthetic mini-example and acceptance
Vue 3 setup: `const count=ref(1); const doubled=computed(()=>count.value*2);` (Vue imports required).

Synthetic update count to 2 gives doubled 4; reject watcher that writes derived doubled to state and loops back into count.

Only report a test as passed if executed in the relevant installed environment; type-checking, interpreter execution, framework integration and production behavior are distinct. Correct failed checks and rerun within scoped authority.

## Source family and limits
Vue: Vue computed: https://vuejs.org/guide/essentials/computed.html ; watchers: https://vuejs.org/guide/essentials/watchers.html

Checked 2026-12-31; original workflow informed by these primary references rather than copied text. Verify installed version and authorization, preserve existing conventions, and do not install paid tools, publish or modify external systems without approval.
