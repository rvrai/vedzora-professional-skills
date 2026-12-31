---
name: 3d-character-rigging
description: "Rig an original stylized character with repeatable hierarchy, deformation controls, pose verification and target-safe exports."
---

# 3d character rigging

## Workflow
1. Decide body proportions, motion range, silhouette and required expressions before building bones. Name joints consistently; store neutral/rest pose and scale.
2. Align skeleton with anatomy or stylized movement. Choose FK for deliberate arcs, IK for planted feet or reachable hands. Define constraints and IK/FK switches only where necessary; avoid cyclic dependencies.
3. Assign weights and inspect extremes of motion; adjust vertex groups, especially shoulders, elbows, hips and fingers. Test volume preservation and contact, rather than trusting auto-weighting.
4. Set control limits, root motion convention and pose reset. Add facial shapes only when story requires them. Verify 3D mesh and animation exports with target format.
5. Test a short walk, reach, turn and hold with planted feet; note drift, clipping, pops and deformation. For nonhuman figures test intended joint behavior rather than imposing human proportions.
## Example
For an original friendly robot, joint pieces should preserve rigid surfaces; hinge constraints, simple IK legs and direct facial plate animation are more appropriate than soft body weights.
## Review
Maker delivers rig map, neutral pose, motion tests and export receipt; senior checks posing usability, silhouettes, intersections and target import. Respect performer consent for captured motion, never infer identity from motion.

## Primary references
- [Blender 4.5 Armature modifier](https://docs.blender.org/manual/en/4.5/modeling/modifiers/deform/armature.html)
- [Khronos glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) — interchange, not a renderer quality standard.
