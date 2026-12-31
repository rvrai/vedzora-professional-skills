---
name: 3d-scene-planning
description: "Plan a 3D visual scene, camera coverage, asset scope, unit conventions and resource budget for original creative work."
---

# 3d scene planning

## Workflow
1. Define final still, sequence or real-time target, camera moves, resolution, duration, frame rate and render deadline. Identify the actual hardware and software version.
2. Create an overhead blockout using proxies, consistent units, meaningful pivots, stage axes and scene collections. Set camera near/far limits, note occlusion and framing, and keep foreground, subject and background separable.
3. Decide which objects deserve geometric detail based on projected screen size and whether close-up, shadow or reflection exposes them. Reuse instancing for repetitive objects. Keep texture and geometry budgets explicit.
4. Choose real-time raster or physically based offline rendering by actual visual demands; render one representative test frame and a short moving segment before investing in the full scene.
5. Record asset origins, license, modifications and intended deliverable. Use owned or properly licensed assets; no identifiable private people or copied proprietary scene sets without permission.

## Decision example
A small greenhouse explainer needs one original plant, pot and bench model, repeatable leaves, simple indirect lighting and two camera positions. A product close-up needs more accurate material response and bevels, not necessarily more background detail.
## Review and evidence
Maker supplies annotated blockout, shot list, resource estimates and sampled timing. Senior checks spatial continuity, visual focal point, scope, source rights and hardware-fit. Export/import a smoke test, and record what animation and material features survive interchange. Reject promising a final render schedule before measuring; distinguish estimated and timed frames.

## Primary references
- [Blender 4.5 LTS modeling introduction](https://docs.blender.org/manual/en/4.5/modeling/introduction.html)
- [Khronos glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) — interchange, not a renderer quality standard.
