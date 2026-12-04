# Line chart

## Best for

Continuous trends over time or a sequential index (signups per week, latency per release) where the direction and rate of change is the message. Four variants share the plot conventions: a slopegraph for change between exactly two states, a ridgeline for one distribution per series on a shared amplitude, a streamgraph for a total and its composition across many periods, and a bump chart for rank movement across 3 to 6 snapshots.

Values are drawn, not data-bound; for live data use Mermaid `xychart` or a charting tool.

## Layout conventions

- Plot inside a 1000x500 page: plot area from x 80 to 960 and y 40 to 420, period captions at y 430, legend rule at y 462 with `LEGEND`, an optional right-aligned source note, and the keys below it. The value-axis caption sits horizontally above the plot (`text;fontSize=10;fontColor=#666666;`), not rotated.
- Axes, gridlines, ticks and baselines are free-standing edges (`endArrow=none;rounded=0;` with `sourcePoint`/`targetPoint`): axes `strokeColor=#333333;opacity=40` to `60`, gridlines `strokeColor=#666666;opacity=20`. Slopegraph, ridgeline, streamgraph and bump draw no gridlines.
- A series without dots is one free-standing edge with an `<Array as="points">` waypoint per data point. A series with dots is drawn as one straight edge per pair of adjacent dots, so no polyline runs through a dot vertex; dots are `ellipse;aspect=fixed;strokeColor=none;` 8px focal, 6px otherwise, and only where the source marks points (focal series in a line chart, both ends in a slopegraph, every vertex in a bump chart).
- Line chart colours: focal `strokeColor=#d79b00;strokeWidth=2.5`, others in palette strokes (`#82b366`, `#6c8ebf`, then `#9673a6`, `#b85450`) at 1.5. Variants use one accent series and an ink ramp for the rest: `strokeColor=#333333` with `opacity=80` down to `62` (never below 53), so focus is carried by stroke weight, not hue.
- Slopegraph and bump labels: name right-aligned ending at x 270 and value or `#rank` ending at x 304 on the left, mirrored from x 696 and 730 on the right, 16px high and centred on the data y. Data y values are placed exactly, off the 10px grid; never nudge a point to free a label.
- Filled areas (ridgeline, streamgraph) are `shape=mxgraph.basic.polygon;polyCoords=[[x,y],...];polyline=0;` with coordinates relative to the shape's box (0 to 1). Ridges overlap the row above by design and stream layers tile with overlapping boxes, so each area sits in its own `group;` container (a ridge's group also holds its name and range labels). Ridge fill `fillColor=#333333;fillOpacity=12`, focal `fillColor=#ffe6cc;strokeColor=#d79b00`; stream layers `fillColor=#333333` at `fillOpacity` 78 to 30 by size, focal `fillColor=#d79b00`, all with a 1px `strokeColor=#ffffff` hairline.
- Polygons draw straight segments: the streamgraph source smooths its boundaries with Catmull-Rom curves, this port does not, which keeps every vertex on its true value.
- Legend keys: a 24px line (plus its dot when the series has dots) for line series, a swatch for areas; stream keys print each layer's total (`Unit · 789 min`). Wording stays skin-neutral: "strongest tone", never "darkest".

## Budget

Line chart: 4 to 12 points, at most 5 series. Slopegraph: exactly 2 states, 4 to 10 series. Ridgeline: 3 to 12 ridges, 8 to 40 bins. Streamgraph: 3 to 24 periods, 2 to 6 layers. Bump: 3 to 6 snapshots, 4 to 8 series. Exactly one focal series in every variant.

## Anti-patterns

- More than 5 line series, dots on every series, or smoothed curves over sampled data.
- Slopegraph axes with different scales or origins, or an endpoint moved to make room for its label.
- Per-ridge normalisation, or a ridge baseline moved off the fixed pitch.
- One hue per series in a variant instead of the ink ramp plus one accent.

## Templates

- `templates/line.drawio` (vertex budget: 30): signups per week over 8 weeks, Organic focal with dots, Direct and Referral, gridlines and a legend.
- `templates/slopegraph.drawio` (vertex budget: 40): p95 response time before and after for 5 services, Recommender focal as the only regression.
- `templates/ridgeline.drawio` (vertex budget: 40): latency distributions for 5 services on one 2.4px-per-percent amplitude, checkout-api focal with a second peak.
- `templates/streamgraph.drawio` (vertex budget: 40): build minutes per week for 5 pipelines over 12 weeks on a symmetric baseline, End-to-end focal with one landmark.
- `templates/bump.drawio` (vertex budget: 60): download rank of 6 packages across 4 quarters, legacy-http focal falling from first to sixth.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
