# Pyramid / funnel

## Best for

A ranked hierarchy where the narrow end is the claim: hierarchy of needs, value pyramids, content importance stacks, prioritisation ranks, and conversion funnels (point down, narrow end = converted group).

Prefer Tree when the levels have parent-child links, and a bar chart when the layers are categories to compare rather than ranks. Pick one orientation per diagram: pyramid (apex up) or funnel (narrow end down), never both.

## Layout conventions

- 4 to 6 layers stacked so they touch, one consistent height (100px in the template). The apex is `triangle;direction=north;` and every other layer is `shape=trapezoid;perimeter=trapezoidPerimeter;fixedSize=1;size=80;`. With `size` equal to the per-layer width step (each layer 160px wider than the one above) the slopes line up into one silhouette. A funnel uses `direction=south` on the trapezoids and the triangle.
- Name and sublabel live in the layer's own value: `<b>Name</b><br><font color="#666666">sublabel</font>`. The apex sets `verticalAlign=bottom;spacingBottom=10;` so the text sits in the wide part of the triangle.
- Layers use the `neutral` role (`#f5f5f5`/`#666666`); exactly one layer uses `accent` (`#ffe6cc`/`#d79b00`): the apex of a pyramid, the conversion layer or the bottleneck of a funnel.
- Side annotations (cadence, counts, drop-off `-40%`) are `text` cells 20px right of each layer's edge, vertically centred on it; the focal annotation uses `fontColor=#d79b00`.
- Optional left axis: a free-standing edge with `endArrow=block` and a rotated label (`text;horizontal=0;`) such as "RARER · FEWER · COMPOUNDS".
- Caption under the base, then a legend strip below a free-standing rule: accent swatch, neutral swatch, and a note on what width means.

## Budget

4 to 6 layers, one focal layer, one annotation per layer. Name at most about 20 characters, sublabel at most about 28. When widths show real funnel data they must be honest (proportional to the count); the template's equal width steps show rank only.

## Anti-patterns

- 7 or more layers: compress or split.
- A pyramid for data with no hierarchy (use a tree or a bar chart).
- Equal width steps on a data funnel whose drops are unequal.
- Accent on the base layer, which dilutes the "apex is rare" signal.

## Templates

- `templates/pyramid.drawio` (vertex budget: 20): four content layers (Short posts, Essays, Long-form guides, Flagship book) with the apex focal, cadence annotations, a rarity axis, and a bottom legend.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
