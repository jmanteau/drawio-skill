# Radar

## Best for

Comparing 3 to 5 entities across 3 to 5 quantitative criteria on one normalised 0 to N scale: capability matrices, backend or vendor evaluations, team scorecards. Use it where a comparison table runs out of horizontal room and the shape of each option is the point. With 2 entities a bar chart or a two-row table is clearer; with one series over cyclic categories use Polar.

## Layout conventions

- N axes (3 to 5) equally spaced, first axis at the top, clockwise. Vertex `i` at fraction `f` of radius `R`: angle `-90 + 360 * i / N` degrees, point `(cx + f*R*cos, cy + f*R*sin)`.
- Five grid rings at 0.2 to 1.0 of the radius, each a closed free-standing polyline edge: `sourcePoint` and `targetPoint` both at the axis-0 vertex, the other vertices as waypoints. Style `endArrow=none;startArrow=none;rounded=0;strokeColor=#666666;opacity=20;` (outer ring `opacity=40`).
- Spokes are free-standing straight edges from the centre to each outer vertex, `opacity=40`, no arrowheads.
- Axis labels are bold 12px text cells about 10% outside the outer ring: centred above the top axis, `align=left` on the right half, `align=right` on the left half.
- Scale ticks (2, 4, 6, 8, 10) only on the top axis, 9px `#666666`, right-aligned just left of the spoke.
- Each entity is one closed free-standing polyline edge (same construction as a ring) in its palette stroke colour (`#82b366`, `#6c8ebf`, `#9673a6`, ...), `strokeWidth=1.5`. Edges cannot fill, so series are stroke only.
- The focal entity uses `strokeColor=#d79b00;strokeWidth=2.5;` and is the only series with vertex dots (10px `ellipse;fillColor=#d79b00;strokeColor=none;`). Write it last so it paints on top.
- Legend as a bottom strip: a short line swatch per entity in its stroke, focal first, plus an italic note on the reading.
- Values are drawn, not data-bound; for live data use Mermaid `radar` or a charting tool.

## Budget

3 to 5 axes, 3 to 5 entities, one focal entity, all axes on the same normalised scale starting at 0.

## Anti-patterns

- Axes on different native scales without normalising, or an inner ring that starts above 0 to exaggerate differences.
- Dots on every series; only the focal carries them.
- More than 5 series, or a distinct hue per series when only the focal needs attention.
- Non-quantitative axes mixed with measurable ones.

## Templates

- `templates/radar.drawio` (vertex budget: 30): four storage backends (MinIO, Amazon S3, Ceph, Google Cloud Storage) scored on five workload dimensions, MinIO focal.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
