---
name: 3d-asset-optimization-and-interchange
description: "Optimize original or authorized 3D assets for target delivery with measured quality, geometry/texture budgets, runtime compatibility and reimport evidence."
---

# 3d asset optimization and interchange

## Workflow
1. Inventory asset geometry, texture dimensions/channels, animation, skin, draw calls/material groups, extensions and source license. Define target hardware, viewer/runtime, projected screen size and performance budget.
2. Reduce geometry by deleting invisible detail, using appropriate level of detail, merging only where it reduces runtime overhead without breaking culling/animation, and retaining silhouettes and deformation-supporting edges. Keep high-fidelity master.
3. Optimize textures by perceptual importance, resolution, mipmaps and compression. Preserve normal/roughness data semantics; check KTX2/Basis or geometry compression support before relying on extension. Smaller download is not equivalent to lower decode/GPU cost.
4. Decide whether glTF/GLB suits realtime interchange, native scene for editing, or separately supported interchange for more complex features. Map coordinate/unit conventions, pivots, material features, skin and animation. Validate required extensions and fallback.
5. Reimport into actual target, compare bounds, silhouette, material, animation duration, textures, UV seams, load time and frame cost. Inspect file contents for accidentally bundled copyrighted source assets, hidden data or external URIs.
## Example
Original plant model for modest laptop: instantiate leaves, use texture tiers matched to screen size, simplify distant pots and benchmark compressed/uncompressed asset in actual viewer. Avoid treating one polygon budget as universal.
## Review
Maker reports before/after bytes, geometry and texture inventory; senior reviews perceptual degradation; technical reviewer measures decoding, rendering and import; rights reviewer confirms bundled assets. Block release on missing required extensions or lost meaningful animation.

## Primary references
- [Khronos glTF](https://www.khronos.org/gltf/)
- [glTF 2.0 Specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)
- [Khronos KTX](https://www.khronos.org/ktx/)
