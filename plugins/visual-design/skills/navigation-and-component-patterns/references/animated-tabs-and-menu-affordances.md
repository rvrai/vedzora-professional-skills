# Animated tabs/navigation, origin-aware menus and expanding search
Choose semantics before decoration: tabs switch panels, navigation links move destinations, toggles communicate state, menus expose actions.

## Original variants (not visual source copies)
- Sliding Pill / Tap pill glide: selected underlay interpolates between fixed option rectangles only after accepted selection. On narrow width, reset geometric measurements upon resize and locale change.
- Liquid Swell: local pseudo-element grows subtly behind selection, clipped within reserved bounds.
- Floating Notch: decorative cutout near chosen navigation item; preserve contrast and content space.
- Icon Fill: chosen icon changes outline to fill plus explicit text/current state; shape change optional; never hide all labels.
- Expanding Label: animate optional extra label in reserved space; accessible names and destination widths remain stable; do not force truncation of key names.
- Bubble Float: selected decoration rises in reserved space; target and focus ring stay fixed.
- Origin-aware menu: optional origin at trigger edge; anchor/portal positioning and flip should keep menu visible. Focus interaction remains APG behavior.
- Search expand: optional chrome grows but input value, name and focus persist; Escape behavior documented, no arbitrary focus movement.

```css
.nav-item { position: relative; }
.nav-item::before {
 content: ""; position: absolute; inset: .25rem;
 border: 1px solid transparent; border-radius: 1rem;
 opacity: 0; transform: scale(.96); pointer-events: none;
 transition: opacity 140ms, transform 140ms;
}
.nav-item[aria-current="page"]::before {
 border-color: currentColor; opacity: 1; transform: none;
}
.nav-item > span { position: relative; }
@media (prefers-reduced-motion: reduce) {
 .nav-item::before { transition: none; transform: none; }
}
```
The simplified pattern uses aria-current only for actual page links; a real tabs widget instead uses tablist/tab/tabpanel and aria-selected per semantic contract. Do not combine them indiscriminately.

## Browser acceptance
Test rapid repeated keyboard and pointer actions, click and back, deep link, resize mid-animation, long translated text, RTL if applicable, zoom, selected and focus contrast, reduced motion, missing CSS animation support. For menu test Escape/focus return, anchor clipping, scroll, touch. For search test typing before expansion finishes, result/error and Escape without input loss. Compare fixed target bounds and assert actual selected state independently of animation. Profile on target device.

Sources: [APG patterns](https://www.w3.org/WAI/ARIA/apg/patterns/), [Radix Tabs](https://www.radix-ui.com/primitives/docs/components/tabs), [Material tabs](https://m3.material.io/components/tabs), [Apple tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars).
