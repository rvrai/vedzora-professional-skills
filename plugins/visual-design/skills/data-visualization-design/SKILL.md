---
name: data-visualization-design
description: "Design trustworthy charts, dashboards, tables and interactive visualizations from verified data by choosing encodings, scales, uncertainty treatment and accessible equivalents."
---

# Data visualization design

## Start with the question and dataset
Identify user decision, data provenance, time zone, units, denominator, filter scope, missingness, refresh date and uncertainty. Ask whether a single number, table or chart best addresses the task. Never fabricate values/benchmark claims or use real sensitive records in demos. Preserve exact aggregation definitions.
Map question to encoding:
- Comparing categories: sorted horizontal bars or dot plot; bars encode length and ordinarily start at zero.
- Trends: line or points ordered by time, with actual date intervals. Clearly mark gaps; don't interpolate missing values without a declared model.
- Distributions: histogram with explicit bin definition, box or quantile representation; show sample size and avoid hidden outliers.
- Relationships: scatterplot, with uncertainty and units as applicable; association does not establish causation.
- Part-to-whole: stacked bars if shared denominator valid and comparison useful; a simple table may be clearer than many pie slices. Avoid 3D decoration or area distortions.
- Geographic values: area normalization for rates where appropriate; provide alternatives to a map when spatial reading isn't the principal task.

## Make the encoding honest
Use visual channels appropriately: position/length for precise comparisons, color hue to distinguish categories and ordered lightness for magnitude. Labels, shape, pattern or line style should encode meaningful distinctions independent of hue. A diverging scale needs a meaningful center; a log scale needs clear labeling and handling of nonpositive values. Do not employ a dual axis to imply unrelated series move together. If a line graph uses a non-zero y axis for legibility, disclose scale and avoid implying a zero baseline. Show intervals and uncertainty when they materially affect interpretation.
Distinguish blank, unavailable, suppressed and zero. Label denominators, units, scope and time window. Show stale/offline/error rather than a fabricated zero or success. State filtered subsets and enable reset/recovery; don't use hidden exclusions to make a chart attractive.

## Workflow
1. Build one synthetic fixture with values, units, timestamp and at least one missing/edge case. Check aggregator and filters; compare plotted values against original input and expected totals. Verify any real data independently rather than reusing fixture numbers.
2. Sketch encoding and accessible equivalent: meaningful heading/summary, value/unit labels, legend source and scale, accessible table or detailed text when necessary. Decorative chart elements should not pollute the accessibility tree. For interactive charts keyboard and touch must access meaningful values/filters, not hover only; ensure visible focus and sensible announcements. Prefer native HTML table for non-interactive data.
3. Create responsive layout for small screens and zoom. Test axis overlap, long labels, mobile tap targets, filter chips, missing rows and extreme scales. Provide table alternative without losing necessary values.
4. Test data math with zero/negative, null, all equal, large range, single record, time boundary, locale and empty/denied states. Confirm screen matches current filter and data date; verify no private data exposed in screenshots/exports.
5. Review visual and data accuracy separately. A successful render isn't proof of source correctness.

Original fixture: January 10, February null (missing), March 12, units orders; line should break or explicitly show unavailable February, not imply zero or a specific interpolated value. A separate textual/table equivalent lists all dates and missing status.

## Review
Maker proposes encoding and reading task, analyst checks definitions and values, senior resolves chart choice/scaling/uncertainty tradeoffs, reviewer independently compares fixture/data values and interaction alternatives, lead owns business metric definitions. Deliver chart rationale, data definitions, rendered artifact where authorized, alternate representation and reproducible data/interaction test matrix. Fail when scale/denominator misrepresents values, uncertainty material to interpretation is omitted, or required task information is inaccessible.

## Sources
- [ONS data visualization service manual, axes/gridlines](https://service-manual.ons.gov.uk/data-visualisation/guidance/axes-and-gridlines), [bar chart](https://service-manual.ons.gov.uk/data-visualisation/chart-types/bar-charts), [showing uncertainty](https://service-manual.ons.gov.uk/data-visualisation/guidance/showing-uncertainty-in-charts) — official statistical presentation guidance, apply to context.
- [W3C WAI complex images](https://www.w3.org/WAI/tutorials/images/complex/) and [APG table](https://www.w3.org/WAI/ARIA/apg/patterns/table/) — alternate information and semantics.
- [WCAG 2.2 Recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/) — applicable 1.1.1, 1.3.1, 1.4.1/1.4.11, 2.1.1.
