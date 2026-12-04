# Bar

## Best for

Comparing one discrete quantity across 4 to 8 categories or intervals: sprint velocity, monthly revenue, feature adoption, cohort counts. The dumbbell variant compares exactly two values per category when the distance between them is the message: before and after, committed and delivered, target and actual.

Prefer Waterfall when signed steps reconcile a start total to an end total, Treemap when the parts make one whole, and Line when the series is continuous in time.

Values are drawn, not data-bound; for live data use Mermaid `xychart` or a charting tool.

## Layout conventions

- Vertical columns by default; switch to horizontal bars when labels are long or there are more than 8 categories. The value axis starts at 0.
- Axes are free-standing edges (`endArrow=none;strokeColor=#666666;`); 4 to 6 horizontal gridlines are free-standing edges with `strokeColor=#666666;opacity=20;`. Tick labels are right-aligned `text` cells (`fontSize=10;fontColor=#666666;`) left of the y-axis; the axis title sits above it in bold caps.
- Bars are `rounded=0;fillColor=#f5f5f5;strokeColor=#666666;` on an even pitch, bar at least 50% of the pitch (70px on a 110px pitch). The value is the bar's own label, drawn above it with `verticalLabelPosition=top;verticalAlign=bottom;`, so no text cell overlaps the bar.
- One focal bar at most: `fillColor=#ffe6cc;strokeColor=#d79b00;fontColor=#d79b00;`, and its category label in `#d79b00`.
- Category labels are bold `text` cells centred under each bar; legend as a bottom strip naming the focal bar and the other bars.
- Dumbbell: horizontal only, one row per category on a 50px pitch, row labels right-aligned left of the plot. Two 12x12 `ellipse;aspect=fixed` dots per row on one shared scale: the reference series hollow (`fillColor=#ffffff;strokeColor=#666666;strokeWidth=1.5;`), the other solid (`fillColor=#333333;`), so fill weight, not hue, tells them apart. A free-standing connector edge (`strokeColor=#333333;opacity=55;`) runs between the dots; each dot carries its value as its own label on the outer side (`labelPosition=left;align=right;` or `labelPosition=right;align=left;`). Vertical gridlines at each tick; the axis line replaces the gridline at the axis floor.
- The dumbbell axis may start above zero, because position, not bar length, carries the value; bars must still start at zero.

## Budget

4 to 8 bars or rows, at most 1 focal bar, at most 2 series (grouped bars or dumbbell ends). More than 8 categories: group into periods or split the chart. Dumbbell pairs need at least 16px between dot centres; never clamp a smaller gap apart.

## Anti-patterns

- A truncated value axis: a scale that does not start at 0 distorts every comparison.
- Accent on more than one bar, or one hue per bar with no categorical meaning.
- 3-D extrusion, shadows, or category labels rotated more than 45 degrees.
- A dumbbell with a third dot, or a connector narrated as movement: it is a gap, not a trajectory. State the row order in the legend.

## Templates

- `templates/bar.drawio` (vertex budget: 30): story points for sprints S1 to S8 on a 0 to 120 scale, Sprint 5 focal as the record high.
- `templates/dumbbell.drawio` (vertex budget: 40): committed against delivered story points for sprints S1 to S8, hollow and solid ends on a 60 to 120 axis, rows in sprint order.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
