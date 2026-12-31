---
name: 3d-rigid-body-simulation
description: "Use benign rigid body simulation for creative scenes, stacking, rolling objects and decorative motion with stable constraints, cache validation and artistic review."
---

# 3d rigid body simulation

## Workflow
1. Define visual outcome, frame rate, scale, collision geometry and intended motion. This skill applies to art, toys, nonviolent education and decorative scenes only; not weapon-related hardware or validation.
2. Choose keyframed motion for exact authored paths, rigid simulation for natural contacts/rolling/stacking, or hybrid with controlled constraints. Use simplified collider shapes where visually appropriate; establish active vs passive surfaces.
3. Set scene units and reasonable mass/friction/bounce consistent with intended artwork. Test one contact at a time; avoid initial interpenetration and scale errors. Increase solver substeps only after observing jitter or tunneling; verify performance and don't overstate physical accuracy.
4. Cache/bake a defined frame range only after setup is stable; save source before bake, invalidate cache after geometry/time/physics edits. Keep deterministic expectations tied to tool version and settings; don't assume bit-for-bit results between machines.
5. Review key frames and full playback for jitter, impossible penetration, unexpected jumps, continuity and camera coverage. Export baked transforms or render sequence when target does not simulate same physics.
## Example
An original wooden block stack settles on a shelf. Use simple box colliders and passive shelf; compare keyframe alternative if exact timing is required. Test initial overlap, stability and representative frames before full render.
## Evidence and senior review
Creator provides visual goal, solver settings, cache range and clip; senior checks visually credible contact and resource cost; developer verifies cache invalidation and playback/import. Results are creative approximations and not engineering safety evidence.

## Primary references
- [Blender 4.5 LTS rigid body world](https://docs.blender.org/manual/nb/4.5/physics/rigid_body/world.html)
- [Blender baking physics](https://docs.blender.org/UATEST/manual/en/4.5/physics/baking.html)
