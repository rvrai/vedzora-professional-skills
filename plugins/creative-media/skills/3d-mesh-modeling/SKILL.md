---
name: 3d-mesh-modeling
description: "Build and critique original 3D geometry with silhouette, topology, scale and export validation for visual scenes."
---

# 3d mesh modeling

## Workflow
1. Start with design orthographic views or proxy dimensions. Blockout using primitives, then test silhouette from actual shot angles.
2. Select hard-surface bevel + weighted/appropriate normal strategies, sculpt and retopology for organic forms, curves for cables or vegetation, or low-poly stylization when intentional. Use modifiers until topology is stable; preserve a non-destructive source.
3. Place deformation-supporting loops around joints where rigged. Avoid needless geometry in flat areas; inspect non-manifold edges, inverted normals, disconnected pieces and self-intersection according to target.
4. Specify unit scale, origins, transforms and pivot; check mirrored geometry and normals. Static props may use triangles; deformation topology needs tested edge flow, not an unconditional quad rule.
5. Export a target-format test and reimport it; compare bounds, appearance and triangle count. Preserve source and versioned export.
## Example
For an original stool model, shape seat, legs and braces with credible silhouette; bevel visible edges, align pivot to floor and make dimensions consistent. A close-up cloth cushion needs sufficient curvature and UV/rig support; a background stool can use fewer triangles.
## Review
Maker supplies wireframe, silhouette sheet, scale notes and target export. Senior checks geometric integrity in intended poses/shots and verifies budget; target owner verifies mesh imports. Do not recreate proprietary models from unlicensed references.

## Primary references
- [Blender 4.5 LTS Modeling](https://docs.blender.org/manual/en/4.5/modeling/introduction.html)
- [Khronos glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) — interchange, not a renderer quality standard.
