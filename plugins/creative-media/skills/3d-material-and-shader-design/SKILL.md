---
name: 3d-material-and-shader-design
description: "Design physically plausible or intentionally stylized 3D materials using measured appearance, material semantics and shader performance checks."
---

# 3d material and shader design

## Workflow
1. Set visual intent and renderer; distinguish surface appearance from scene lighting. Establish reference under comparable lighting using original/authorized samples.
2. Use physically based metallic/roughness for conventional surfaces, separate dielectric and conductor behavior, or stylized shaders when the goal is illustration. Set translucency/transmission deliberately; transparency is not interchangeable with physical refraction.
3. Test parameters on simple swatches under neutral, bright and grazing light. Verify texture data spaces and alpha blend/cutout behavior; check roughness variation without baking lighting indiscriminately.
4. Evaluate shader cost, overdraw and feature support; bake nonportable effects into permitted maps when target needs interchange. Avoid using expensive procedural graph complexity if a simple material is equivalent.
5. Preview the actual subject under final lighting and test reimport if exporting.
## Example
A ceramic mug uses nonmetallic material with subtle roughness variation and a controlled rim; metal spoon uses conductor response with a different roughness. A stylized toy may use flat bands of shade but still needs readable volume.
## Review
Maker supplies swatches, parameter range notes, texture origins and target render. Senior compares materials under identical light and identifies mismatch vs lighting. Engineering confirms shader performance and fallback. No copied shader code or texture assets without rights.

## Primary references
- [Khronos glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) — interchange, not a renderer quality standard.
- [Blender 4.5 modeling introduction](https://docs.blender.org/manual/en/4.5/modeling/introduction.html)
