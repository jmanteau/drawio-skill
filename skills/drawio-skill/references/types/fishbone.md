# Fishbone

## Best for

Structured root-cause analysis: one observed effect, causes grouped by category, sub-causes hanging off each category. The standard artefact of an incident post-mortem, used when the reader needs to see what was investigated, not only the conclusion.

Prefer Flowchart when causes chain into each other, and Tree when the grouping is a hierarchy rather than contributing factors to one effect.

## Layout conventions

- The spine is a free-standing edge (`sourcePoint` only) that ends on the effect box: `endArrow=block;endFill=1;strokeWidth=2;strokeColor=#333333;`, entry pinned at `entryX=0;entryY=0.5`.
- The effect is a rounded box at the right end of the spine with a small "EFFECT" kicker and the observed symptom in bold.
- Categories alternate above and below the spine as rounded tags (`rounded=1;fontStyle=1;fontSize=14;fillColor=#ffffff;strokeColor=#333333;`). Each bone is a straight edge from the tag (`exitX=0.5`, `exitY=1` above, `exitY=0` below) to a `targetPoint` on the spine; diagonal bones are the type's semantics, so these edges are not orthogonal.
- Sub-causes are short horizontal free-standing edges (`strokeColor=#666666`) touching the bone, with a right-aligned monospace text label to their left.
- Exactly one confirmed root cause: its bone uses `strokeColor=#d79b00` and its tag the accent fill. The effect box is the second accent element; everything else stays neutral.
- Legend strip at the bottom: category bone, root-cause bone, sub-cause tick, effect swatch.

## Budget

At most 5 categories, 3 sub-causes per category, 18 sub-causes in total, and 2 accent elements (root-cause bone and tag, effect box).

## Anti-patterns

- A category with no sub-causes: delete the bone until there is a finding under it.
- Accenting more than one root cause; two confirmed causes are two diagrams or one merged cause.
- Phrasing the effect as a fix ("Add a p99 alert"); the box states what was observed.

## Templates

- `templates/fishbone.drawio` (vertex budget: 30): checkout p99 latency incident with five categories (People, Runtime, Deploy, Observability, Data), Data as the confirmed root cause, and a bottom legend.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
