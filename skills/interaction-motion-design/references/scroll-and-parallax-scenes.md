# Scroll animation and parallax scenes
Select scroll-linked decorative effects only when they contribute orientation or storytelling. Native scrolling, anchors and reading order remain authoritative.

## Implement in layers
- Build ordinary semantic sections with text, images of reserved aspect ratio, and headings visible without JS.
- Add an independent decorative visual layer; modest relative movement can communicate depth. Preserve reading surfaces and hit targets.
- Prefer supported declarative scroll timeline for optional progress; otherwise static visual or bounded scroll observation. Do not attach expensive layout reads/writes per scroll event.
- Use sticky scenes only after testing short viewports, keyboard and zoom; no trap or forced dwell. A media showcase has actual pause control and still alternative.
```css
.scene { position: relative; overflow: clip; }
.scene .art { pointer-events: none; }
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .scene .art {
      animation: drift linear both;
      animation-timeline: view();
    }
  }
}
@keyframes drift {
  from { transform: translateY(-8px); }
  to { transform: translateY(8px); }
}
```
This optional example animates an ornamental art layer only. Meaningful content remains stationary and complete; the fallback needs no duplicate content.

## Browser acceptance
Scroll with wheel, touch, Page Down, Home/End, anchor links, find-in-page, keyboard focus traversal and at 200% zoom. Verify text never disappears outside transient decorative layers, no horizontal overflow, sticky does not cover the focus target and pause works. Emulate reduce-motion and no feature support; static content must match. Profile scroll responsiveness on slow device, check paint cost, and stop any imperative animation when offscreen or document hidden.

Sources: [Scroll-driven Animations 1](https://www.w3.org/TR/scroll-animations-1/), [Media Queries 5](https://www.w3.org/TR/mediaqueries-5/), [WCAG 2.2](https://www.w3.org/TR/2023/REC-WCAG22-20231005/). Verify actual feature support, do not infer from spec existence.
