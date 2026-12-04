# Waterfall

## Best for

Showing how a start total becomes an end total through signed contributions, when the running total is the story: budget bridges (FY25 base to FY26 plan), headcount walks, P&L walks, conversion gain and leak.

Prefer the dumbbell (see Bar) when only the gap between two endpoints matters, Bar for independent category comparisons, and Sankey when a quantity splits and merges across stages.

Values are drawn, not data-bound; for live data use Mermaid `xychart` or a charting tool.

## Layout conventions

- Vertical columns only, left to right in narrative order: start total, each signed bridge, at most one subtotal, end total. Equal-width bars on an even pitch (100px on 140px).
- Axes and gridlines as in Bar: free-standing edges, gridlines `strokeColor=#666666;opacity=20;`, value axis from 0, axis title above the y-axis with the unit.
- Totals anchor on the baseline and are the heaviest marks: `fillColor=#f5f5f5;strokeColor=#333333;strokeWidth=2;`. Bridges float between the running totals before and after them.
- Sign by fill weight, not hue: increases `fillColor=#f5f5f5;strokeColor=#666666;`, decreases hollow `fillColor=#ffffff;strokeColor=#666666;`. Print every value with an explicit sign (`+64`, `−38`).
- Value labels are the bar's own label: above totals and increases (`verticalLabelPosition=top;verticalAlign=bottom;`), below decreases (`verticalLabelPosition=bottom;verticalAlign=top;`), because the carry arrives above a decrease.
- A carry connector, a free-standing edge `strokeColor=#333333;opacity=55;`, joins the right edge of each bar to the left edge of the next at the running total it transports.
- At most one focal bridge: `fillColor=#ffe6cc;strokeColor=#d79b00;fontColor=#d79b00;` on the bar and its category label. Legend strip with one key per treatment used.

## Budget

3 to 8 bars including both totals and at most one subtotal, at most 1 focal bridge, one unit throughout. More contributions: merge the tail into a named "Other" bridge or split the walk.

## Anti-patterns

- A floating bar with no carry, or a carry at the wrong level: the walk no longer reconciles.
- Sign by hue alone (green up, red down, or accent on every decrease).
- A truncated value axis, or a start plus bridges that does not add up to the end total.
- Zero bridges drawn as empty columns; state them in the source line instead.

## Templates

- `templates/waterfall.drawio` (vertex budget: 30): monthly cloud spend from FY25 base (240) through headcount, reserved instances, ML workloads, and storage tiering (focal, largest saving) to FY26 plan (236).

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
