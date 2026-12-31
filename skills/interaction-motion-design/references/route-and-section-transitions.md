# Route, shared-element and section transitions

Use the existing interaction-motion skill to choose whether animation earns its place; this is an implementation reference, not an additional mandate.

## Select by context
- Section boundary: adjacent long-form sections may change surface color, use a thin dividing rule or fade optional illustration. Real headings and text exist in static document flow. Do not pin essential controls or force snap.
- Route transition: short crossfade only when it preserves orientation. For large changes, instant replacement plus updated heading is preferable. Never make route/data commit depend on decorative animation.
- Shared element: use matching visual continuity for an item expanding into details (photo thumbnail → product photo); identity must derive from a unique stable item identifier. No duplicated active controls, no misleading apparent persistence.

## Original optional implementation
```js
// SPA pseudocode. Route manager owns history, loading, and focus.
async function showRoute(next) {
  const prepared = await prepareAuthorizedRoute(next);
  if (!isLatestNavigation(next)) return;
  const commit = () => commitRouteAndSetHeadingFocus(prepared);
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reduced && document.startViewTransition) {
    document.startViewTransition(commit);
  } else commit();
}
```
Integrate with actual router cancellation and error flow. The fallback commits exactly once. A pending route announces loading only when useful. A failed route leaves current content accessible and displays retry. A newly clicked route supersedes pending earlier work.
```css
@media (prefers-reduced-motion: reduce) {
  ::view-transition-old(root), ::view-transition-new(root) {
    animation: none;
  }
}
```
For cross-document history, check browser support and real navigation integration, rather than replacing ordinary anchor behavior.

## Browser acceptance
- Open item detail, back, forward, deep link, rapid change A→B→C, failed fetch, offline and stale response. URL, heading, focus and content match final accepted route.
- Repeat with animations unsupported/reduced and keyboard-only; unchanged navigation completion.
- Check scroll position restoration, large text, long titles, screen-reader announcement, no invisible overlay capture, no focusable ghost clone.
- Record route timing and actual browser trace. A still screenshot cannot prove transition.

Primary sources: [View Transitions 1](https://www.w3.org/TR/css-view-transitions-1/), [Media Queries 5](https://www.w3.org/TR/mediaqueries-5/), [WCAG 2.2](https://www.w3.org/TR/2023/REC-WCAG22-20231005/). Implemented features vary by browser and version.
