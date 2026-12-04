# Scatter plot

## Best for

Two continuous variables plotted against each other, where the relationship (or its absence), clusters, outliers, and high or low performers are the message. Three variants share the plot frame: bubble (a third magnitude as area), beeswarm (one distribution of 20 to 300 individuals), and box plot (the five-number summary of 3 to 8 groups on one value axis).

Values are drawn, not data-bound; for live data use Mermaid `xychart` or a charting tool.

## Layout conventions

- Axes, ticks, and gridlines are free-standing edges (`endArrow=none;`, `sourcePoint`/`targetPoint`): axes `strokeColor=#333333`, gridlines `strokeColor=#666666;opacity=20;`, 4 to 6 per axis at equal intervals. Tick values and axis titles are `text` cells; the Y title uses `horizontal=0;`.
- Points are 20x20 `ellipse;aspect=fixed;fillColor=#f5f5f5;strokeColor=#666666;`. One focal point uses the accent (`fillColor=#ffe6cc;strokeColor=#d79b00;`) and carries its label as its own value placed outside (`verticalLabelPosition=top;verticalAlign=bottom;`), so no text cell sits on a point.
- Optional trend line: one dashed edge (`dashed=1;opacity=60;`), only when the trend is visually obvious. Optional quadrant notes in muted `text` at the plot corners.
- Bubble: diameter is `2 * K * sqrt(value)` with one K for the figure, so area encodes the value; draw the largest first and keep bubble boxes apart (move the scale, not the data). Bubble centres and sizes are data-scaled and exempt from the 10px grid.
- Beeswarm: one 10x10 dot per item on a 2 px per ms axis binned to 5 ms, so each bin is one 10px column; dots stack alternately above and below a midline and touch, never overlap. One dot fill for every non-focal dot (`fillColor=#666666`), at most one accent dot, the same size as the rest.
- Box plot: horizontal only. One `rounded=0` box per row from q1 to q3, 40px high; the median is a 2px `#333333` edge through it; whiskers and 16px caps are edges; outliers are 8x8 dots in the series' colours, strictly beyond the Tukey fences.
- Legend as a bottom strip after a gridline rule: the focal swatch and the ordinary mark, plus a note stating the encoding (area scale, packing, or Tukey fences).

## Budget

Scatter 5 to 30 points; bubble 5 to 15 items; beeswarm 20 to 300 dots; box plot 3 to 8 series. One focal element per chart; label the focal and at most 2 to 3 outliers.

## Anti-patterns

- Point labels on every point, or a hue per point with no categorical meaning.
- A forced trend line on genuinely scattered data.
- Bubble radius proportional to the value (squares the claim); use area.
- Beeswarm dots that overlap, or opacity used as a density encoding on top of packing.

## Templates

- `templates/scatter.drawio` (vertex budget: 40): lead time against deploys per week for 12 teams, Platform focal, dashed trend, quadrant notes.
- `templates/bubble.drawio` (vertex budget: 30): p95 latency against error rate for 9 services, area as requests per second, Payments focal.
- `templates/beeswarm.drawio` (vertex budget: 150): 144 request latencies packed on one value axis, req-4c1f focal with two named outliers.
- `templates/box-plot.drawio` (vertex budget: 30): latency five-number summaries for 5 services, Checkout focal, outliers beyond the fences.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
