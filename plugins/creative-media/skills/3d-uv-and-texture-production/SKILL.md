---
name: 3d-uv-and-texture-production
description: "Create UV layouts, bake texture maps, preserve texture color space and inspect seams for original or licensed 3D assets."
---

# 3d uv and texture production

## Workflow
1. Define target map channels, resolution, texel density, memory budget and source rights. Use unique UVs for authored details, intentional mirrored parts only when asymmetry is irrelevant, or tiling for repeating materials.
2. Choose seams in less visible areas; unwrap, inspect checker texture distortion, enforce margin appropriate to texture resolution and mip levels. Keep baking cage and high/low pairing explicit.
3. Bake/test base color, normal and optional AO/maps only as required. Treat data maps such as normals and roughness as non-color data in the renderer; confirm normal-map convention and tangent basis on target.
4. Use lossless working sources and target compression with visual tests. Check texture alignment at native and distant views, seams, filtering and alpha. Fail if material unexpectedly becomes pink/missing on import.
## Example
For an original wooden box, align grain along boards, use consistent texel density and pack seams behind corners; sample close-up and small thumbnails. A repeated wallpaper may use tiling but a unique painted face needs non-overlapping UVs.
## Review
Maker supplies UV checker renders, channel manifest and source rights; senior checks stretching, visible seams, budget and target reimport. Preserve original source, no extraction of third-party texture packs without authorization.

## Primary references
- [Blender 4.5 UV editor](https://docs.blender.org/manual/en/4.5/editors/uv/introduction.html)
- [UV operators](https://docs.blender.org/manual/en/4.5/modeling/meshes/editing/uv.html)
- [Khronos glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) — interchange, not a renderer quality standard.
