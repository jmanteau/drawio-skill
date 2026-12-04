# Polar

## Best for

One quantitative series across 4 to 8 categories whose clockwise order is meaningful: demand by time window, load by hour block, activity by weekday. Use Radar for several entities scored on common criteria, Line for more than eight ordered time buckets, and Bar when circular order adds no meaning.

## Layout conventions

- Categories equally spaced, the first at twelve o'clock, clockwise, in input order (never sorted by value). Category `i` of `N` sits at angle `-90 + 360 * i / N` degrees; its value ray ends at radius `R * v / max`, so ray length alone encodes the value. The scale always starts at 0.
- Five grid rings at 20% to 100% of `R`: `ellipse;fillColor=none;strokeColor=#666666;opacity=25;` (outer ring `opacity=40`). Nest each ring as a child of the next larger one so concentric circles are not overlapping siblings; each ring carries its scale tick (20, 40, ... 100) as a child text cell just left of the top spoke, and the innermost ring carries the `0` label beside the centre.
- Category spokes are free-standing straight edges from the centre to `R`, `endArrow=none;strokeColor=#666666;opacity=25;`.
- Value rays are free-standing straight edges from the centre to the value point with a constant lollipop head: `startArrow=none;endArrow=oval;endFill=1;endSize=6;strokeColor=#666666;strokeWidth=2;`. A value of 0 gets no ray and no head.
- At most one focal category: its ray `strokeColor=#d79b00;strokeWidth=2.5;endSize=8;` written last, and its label `fontColor=#d79b00`.
- Category labels are horizontal text cells at about `1.18 R`: bold name with the value below in 10px `#666666`; centred within 15 degrees of vertical, `align=left` on the right half, `align=right` on the left half. Put the unit once in the subtitle.
- Values are drawn, not data-bound; for live data use Mermaid `xychart` or a charting tool.

## Budget

4 to 8 categories, exactly one series, at most one focal category, five rings, one value label per category.

## Anti-patterns

- Filled wedges, sectors, or a donut hub: area competes with the radius encoding.
- A truncated scale whose minimum is not 0, or a missing value drawn as 0.
- Rotated or tangent category labels.
- Several series on one polar chart; use Radar.

## Templates

- `templates/polar.drawio` (vertex budget: 30): request demand in eight three-hour UTC windows as a percentage of the daily peak, with the 12–15 peak focal.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
