---
name: 3d-animation-and-render-pipeline
description: "Build a reproducible render and animation delivery process with staged tests, frame recovery and visual continuity."
---

# 3d animation and render pipeline

## Workflow
1. Set intended action, key poses, shot timing, frame rate and output resolution. Keep animation frame ranges and timebase consistent with editor; avoid changing rates by metadata alone.
2. Block meaningful poses, then refine timing, anticipation, follow-through, contact and arcs. Camera motion cannot substitute for required character/object animation. Check silhouette and readable timing.
3. Render a low-resolution playblast and receive motion review before expensive frames. Inspect key transitions at normal speed and frame-step; tune interpolation, motion blur and temporal denoising.
4. Benchmark representative frames on actual hardware. Render to an image sequence when interrupted renders must resume; verify unique frame numbers, missing frames, color consistency and hashes/status.
5. Assemble exactly the intended range with audio/captions if authorized, confirm duration/timebase and review final export. Preserve settings, scene version and rollback. On bad frame, rerender bounded range, not all frames blindly.
## Example
An original 4-second bouncing ball at 24 fps requires 96 frames for a half-open timeline, with contact, rising and falling arcs and squash where appropriate. Check that loops do not introduce duplicate hold frames.
## Review
Animator supplies playblast, final range and evidence manifest; senior checks timing and visual continuity; technical reviewer records resource benchmark and verifies no missing frames. Use original or authorized music only; do not reconstruct protected material or presume public access grants rights.

## Primary references
- [Khronos glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) — interchange, not a renderer quality standard.
- [FFmpeg filters documentation](https://ffmpeg.org/ffmpeg-filters.html)
