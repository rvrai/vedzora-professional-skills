---
name: node-event-loop-performance
description: "Diagnose Node.js request handlers blocking the event loop or worker pool; not general concurrency architecture."
---

# node event loop performance

## Workflow
1. Capture runtime version, request workload, event-loop lag, CPU/memory and response latency.
2. Identify synchronous expensive operations, large JSON transforms, pathological input processing, unbounded queueing or threadpool-heavy work.
3. Use async APIs for IO, limit input and concurrency, consider worker threads/streaming/partitioned tasks for CPU-bound work only after measuring overhead.
4. Preserve cancellation/error propagation and reject work beyond limits.
5. Test realistic concurrency and bounded adversarial-size synthetic data, compare p50/p95, memory and error counts; do not infer throughput from one request or one benchmark.
6. Do not load-test external production without approval.

## Decision rules
| Condition | Decision |
|---|---|
| Synchronous IO in request path | Use compatible async API |
| Large CPU-bound compute | Measure offload and bounded input |
| IO queue overload | Bound concurrency and backpressure |
| No workload baseline | Do not claim improvement |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic event loop delay under 100 local requests compared before/after; negative: async function wraps CPU loop yet still blocks main event loop.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: Backend. Original workflow informed by primary documentation: https://nodejs.org/learn/asynchronous-work/dont-block-the-event-loop.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.
