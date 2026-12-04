# Venn

## Best for

Intersections of concepts or domains, shared attributes between categories, "where A meets B", and ikigai-style frames such as desirable x feasible x viable.

Prefer a matrix for 4 or more sets, and Quadrant when the two dimensions are continuous.

## Layout conventions

- 2 or 3 equal `ellipse;aspect=fixed;` circles (radius 200px) overlapping by half a radius; use proportional radii only when the sets genuinely differ in size.
- Each circle uses one palette role with `fillOpacity=50` (primary, success, secondary), so tints compound in the overlaps.
- Each circle is a container (`container=1;collapsible=0;`) and its label (bold name plus small monospace qualifier) is a child `text` cell inside the circle's exclusive region, never on a stroke. This keeps the intended overlaps validator-clean.
- The one focal intersection (the sweet spot) carries a rounded accent label (`fillColor=#ffe6cc;strokeColor=#d79b00;fontColor=#d79b00;`) centred in the shared region.
- Label pairwise overlaps only when they carry meaning; leave them unlabelled otherwise.

## Budget

2 or 3 sets, one focal intersection, labels of one bold word plus at most three small words.

## Anti-patterns

- Unlabelled sets.
- Accent on more than one intersection.
- Labels sitting on circle strokes.
- 4 or more circles where a matrix would be readable.

## Templates

- `templates/venn.drawio` (vertex budget: 10): Desirable, Feasible, and Viable with Shippable as the focal sweet spot.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
