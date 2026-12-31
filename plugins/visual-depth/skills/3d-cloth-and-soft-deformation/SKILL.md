---
name: 3d-cloth-and-soft-deformation
description: "Create safe visual cloth and soft-object motion with pinning, collisions, fabric behavior, cache maintenance and frame review."
---

# 3d cloth and soft deformation

## Workflow
1. Define appearance: drapery, banner, sleeve or cushion. Select cloth solver for flexible surfaces, soft body for general squash/bend, shape keys for controlled stylized deformation or rigged motion when exact performance matters.
2. Prepare clean mesh with adequate resolution where folds deform; fix initial penetration and inconsistent scale. Define pin constraints for attachment points and colliders simplified to preserve visible silhouettes.
3. Tune physical appearance through small tests: stiffness, bending, damping and collision separation. Avoid extreme parameter adjustments to hide bad topology. Use sufficient solver quality for intended motion but measure computation budget.
4. Simulate sequential frames and bake explicit range; invalidate on changes to geometry, scale, pinning, collider motion or timeline. Test beginning, extremes, settling, and target close-up. Avoid overconfidence in arbitrary physical values.
5. Inspect clipping, excessive stretch, jitter, implausible folds and repeated motion. For real-time target, bake deformation/animation or use simpler authored motion, verify format compatibility.
## Example
Original cloth banner pinned along top edge, moving gently in a breeze. Start with sparse mesh, refine where fold silhouette matters, compare original still and animated range. A cushion can instead use sculpted/shape-key compression if exact art direction needed.
## Review
Maker records mesh/pinning, cache settings and clip. Senior checks convincing deformation and intersections; technical reviewer verifies cache lifecycle, resource estimate and target output. No claim that a rendering simulation verifies real material safety.

## Primary references
- [Blender cloth simulation](https://docs.blender.org/manual/id/4.5/physics/cloth/introduction.html)
- [Blender cloth cache](https://docs.blender.org/manual/id/4.5/physics/cloth/settings/cache.html)
- [Blender soft bodies](https://docs.blender.org/manual/en/4.5/physics/soft_body/introduction.html)
