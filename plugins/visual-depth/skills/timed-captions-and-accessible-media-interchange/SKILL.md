---
name: timed-captions-and-accessible-media-interchange
description: "Author and verify accurate timed captions, subtitles, descriptive alternatives and accessible media delivery using appropriate interchange and actual playback tests."
---

# timed captions and accessible media interchange

## Workflow
1. Identify language, speech, meaningful non-speech sounds, speakers and visual information required for comprehension; distinguish accessibility captions from translation subtitles and transcripts. Determine destination caption requirements and whether audio description is needed.
2. Transcribe original/authorized material faithfully, including names, numbers and negations. Automatically generated text is a draft, not proof of accuracy. For dialogue translation preserve meaning and avoid invented claims. Do not transcribe or reconstruct protected song lyrics beyond applicable permissions.
3. Create cues synchronized to speech and meaningful sound, with sensible segmentation and enough read time. Avoid obscuring important visuals; test actual player caption rendering. Choose WebVTT where supported for browser delivery, appropriate destination-specific format otherwise; validate actual syntax/encoding and language labels.
4. For essential visual-only information, provide integrated narration or appropriate audio description/descriptive transcript per destination and applicable accessibility target. Preserve user playback controls; captions should be selectable where appropriate, not mandatory burn-in unless destination requires.
5. Verify export: cues within duration, start/end and no accidental overlaps, accurate speaker/sound annotations, language, encoding, actual playback, caption toggle/accessibility and audio-description option if required. Check mobile/zoom and slow playback. Keep corrected text master and final timed files.
## Original WebVTT illustration
```vtt
WEBVTT

00:00:00.000 --> 00:00:03.000
I place the seed in the pot.

00:00:03.100 --> 00:00:05.000
[Water splashes]
```
Use only corresponding authorized recording; timing is illustrative, not a real transcript.
## Review
Editor verifies words and timing against source; bilingual reviewer checks translation where applicable; accessibility reviewer watches muted and with audio, tests caption toggle/reading and description; technical reviewer validates interchange and actual player. Never claim WCAG compliance from the caption file alone.

## Primary references
- [WebVTT format](https://www.w3.org/TR/webvtt/)
- [WAI captions/subtitles](https://www.w3.org/WAI/media/av/captions/)
- [WAI description of visual information](https://www.w3.org/WAI/media/av/description/)
- [WCAG 2.2](https://www.w3.org/TR/2023/REC-WCAG22-20231005/)
