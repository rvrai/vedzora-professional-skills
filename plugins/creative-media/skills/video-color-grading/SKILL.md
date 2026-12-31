---
name: video-color-grading
description: "Correct and grade authorized footage with color management, scopes, shot matching, output verification and a truthful editorial intent."
---

# video color grading

## Workflow
1. Inventory input transfer functions, primaries and metadata; identify camera log/raw, HDR or SDR. Establish timeline working space and output transform; don't apply conversion LUT twice.
2. Correct exposure, balance and white reference with scopes and reference monitor where available. Match similar shots before creative grade. Avoid clipping meaningful attributes such as skin or product colors.
3. Choose contrast, saturation and palette based on narrative and audience. Selective adjustments should preserve image context and factual interpretation; never misrepresent evidence or product condition.
4. Test gamut, banding, crushed blacks and highlight rolloff on intended displays; distinguish appearance from metadata tags. Verify exported media tags and actual playback. Handle HDR-to-SDR deliberately with suitable mapping.
5. Save grade versions and settings; compare ungraded source. Avoid overwriting originals or applying style intended for different footage without review.
## Example
A rainy plant tutorial can have gentle cool shadows while preserving leaf hues and exposure. Correct mixed-camera white balance before introducing style. Product comparison stays faithful to colors.
## Review
Colorist supplies side-by-side shots and scope evidence; senior reviews coherence and accuracy; reviewer tests export on target pipeline. Do not claim calibrated result without calibration or HDR support based only on filename.

## References
- [Adobe Premiere color management](https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/how-color-management-works.html)
- [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) — version-dependent implementation reference.
