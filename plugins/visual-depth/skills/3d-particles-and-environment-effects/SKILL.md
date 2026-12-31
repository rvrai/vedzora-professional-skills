---
name: 3d-particles-and-environment-effects
description: "Create benign particle, foliage, mist and stylized environment effects with bounded density, seeded variation, performance budgets and readable composition."
---

# 3d particles and environment effects

## Workflow
1. Determine purpose: rain-like atmosphere, floating decorative petals, foliage or dust motes. Decide whether simple layered sprites, instanced geometry, particles or authored keyframes best fit output. No weapon-specific simulation or real-world harmful dispersal modeling.
2. Establish emission region, count/lifetime, scale and variation, seed and motion bounds. Use instancing for repeated meshes, sprites for distant particles, and sensible depth/occlusion tests. Keep important subject/text unobscured.
3. Separate preview/final density and avoid overdraw in many translucent layers. Reduce unnecessary collision complexity; terminate dead/offscreen elements. For interactive work use reduced effects or static option when motion-sensitive.
4. Test representative frames and movement, including starts/stops, loops, clipping, alpha sorting, flicker and low-power performance. Cache or bake for offline sequences where needed.
5. Record random seed, source origins, counts, performance and target constraints. Export actual rendered clip or target-ready scene; verify that target supports material/instancing.
## Example
An original garden scene includes sparse petals drifting near the background. Use low-rate bounded emission and simple repeated mesh; avoid filling the screen or making necessary labels move. Use static petals in reduced-motion mode.
## Review
Maker supplies visual sample and emission record; senior checks scene clarity, natural motion and scope, technical reviewer measures frame/render cost and validates repeatability. Reject uncontrolled particle growth or unverified imported media.

## Primary references
- [Blender particle system introduction](https://docs.blender.org/manual/id/4.5/physics/particles/introduction.html)
- [Blender hair/strand particles](https://docs.blender.org/manual/en/4.5/physics/particles/hair/introduction.html)
