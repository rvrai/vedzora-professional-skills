---
name: container-image-build
description: "Build or review Docker images using minimal reproducible stages, runtime configuration and isolated test; not cloud deployment."
---

# container image build

## Workflow
1. Inspect Dockerfile, build context, base OS/architecture and lockfiles; prefer pinned trusted base versions consistent with project.
2. Use multi-stage build to separate compilation from runtime, copy only needed artifacts, .dockerignore sensitive/unrelated data.
3. Do not bake secrets into args/layers; use supported Secret mounts or authorized runtime injection.
4. Use least-privilege runtime user where compatible and validate file permissions, signal handling, ports and health behavior.
5. Build local if available, verify image digest and layers/history, run isolated synthetic smoke test, record platform and build outputs.
6. No push, paid build or production secrets without authority.

## Decision rules
| Condition | Decision |
|---|---|
| Build deps not runtime | Separate stage |
| Secrets required | Avoid layer persistence |
| Root process unnecessary | Use appropriately scoped runtime UID |
| No Docker runtime | Document untested build |

## Deliverable and review
- Deliver exact system/version or environment, observed baseline, minimal proposed change, relevant safety/permission limits, verification commands or checks, results and remaining holds.
- Junior: reproduce safely and gather inputs; mid: implement scoped change and tests; senior: challenge assumptions, compatibility and failure modes; lead: approve integration and deployment boundaries; independent reviewer: verify evidence and rerun available checks without assuming findings.

## Synthetic evaluation fixtures
Synthetic image serves /health with nonroot UID and no secret file; negative: build copies .env or credentials into final image.

Report actual executed checks separately from illustrative examples; recheck after each correction. Never interpret a passing local fixture as proof of deployed production behavior.

## Source coverage and limits
Family: DevOps. Original workflow informed by primary documentation: https://docs.docker.com/build/building/multi-stage ; https://docs.docker.com/build/building/best-practices/.

Checked 2026-12-31. Recheck installed toolchain/API versions and current official guidance before implementation. No permission to access unauthorized systems, modify production, install paid tooling or send external communications is granted by this skill.
