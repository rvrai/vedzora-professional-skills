---
name: creative-media-release-qa
description: "Validate creative media deliverables against scope, permissions, technical integrity, visual/sound quality, accessibility and target playback before release."
---

# creative media release qa

## Workflow
1. Translate request into deliverable manifest: files, format, dimensions, duration, frame/time base, codec, color profile, audio channels/loudness target, subtitles, source rights and destination constraints. Treat unsupported targets as unverified.
2. Run technical inspection: expected files and names, dimensions, duration, ordered frames, no missing media, correct stream count, timestamps, alpha/profile and metadata. Compare to manifest; separate programmatic probes from subjective quality.
3. Watch/listen to final exported file at normal speed, then spot-check cuts, motion, synchronization, bad frames, readability, audio transitions and final end condition. Validate relevant reduced-motion/flash considerations and captions or descriptive alternatives as scoped.
4. Inspect asset provenance, consent, captions/translation accuracy, factual claims, no sensitive metadata, no unauthorized protected music/media and no hidden source files in archive.
5. Produce pass/fail report with exact sample/whole-file evidence, defect severity, version and reviewer. Retest actual revised output; no release on unverified critical criteria. A local preview is not evidence that a destination successfully plays a file.
## Example
A 30-second video export requires 720 frames at 24 fps on a half-open constant-frame timeline, synchronized narration and captions, no missing transitions and documented rights. Some variable-frame-rate deliveries need timestamp-based validation rather than fixed-count assumptions.
## Review
Maker checks manifest, editor/visual reviewer observes playback, and independent technical reviewer tests final file. Report blocked work accurately; do not publish or send without required approval and verified audience.

## References
- [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html)
- [W3C accessible media](https://www.w3.org/WAI/media/av/)
