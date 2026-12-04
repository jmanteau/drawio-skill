# Design Rules

Taste rules for hand-authored diagrams: what to leave out, how much fits on one page, where the eye should land, and a checklist to run before the first export. They complement the structural conventions in `diagram-types.md` and the spacing tips in `xml-authoring.md` (§ Layout tips); they do not replace either.

## Deletion first

The highest-quality move is usually deletion. A diagram is done when nothing can be removed, not when everything is added.

- Before drawing, ask: would a table or a well-written paragraph do the same job? Lists of things go in a table or bullets; an attribute-only before/after goes in a table; a one-shape "diagram" is a sentence. If the answer is yes, say so and do not draw.
- Every node is a distinct idea. Two nodes that always travel together are one node.
- Every edge carries information. If layout already shows the relationship (containment, adjacency in a lane), drop the edge.
- Every label earns its place. If colour or shape already signals it, drop the label.

### Remove test

Run it on the draft before the first export:

1. Can I remove a node, and would the reader still understand?
2. Can I merge two nodes that always travel together?
3. Can I remove an edge whose relationship is obvious from layout?
4. Can I remove a label that colour or shape already signals?

## Complexity budget

For a hand-authored page (XML written cell by cell):

| Limit | Per page |
| --- | --- |
| Nodes (vertices, excluding containers, lanes, and text-only labels) | ≤ 9 |
| Edges | ≤ 12 |
| Cells using the preset `accent` slot | ≤ 2 |
| Callouts (notes, annotations) | ≤ 2 |

Target density is about 4 out of 10: technically complete, not so dense it needs a guide. Above 9 nodes it is usually two diagrams. Over budget, split into an overview page plus one detail page per collapsed group (draw.io pages in the same file, or `UserObject` links between them), and say in the plan line what moved to detail pages.

Exempt: source-backed imports (`diagramctl.py build`, the `*imports.py` scripts, `sqlerd.py`) and graphs laid out by `autolayout.py`. Their size is the source's size. For a large imported model, offer `diagramctl.py views` to project an executive or per-subsystem view instead of shrinking the model by hand. Type-specific budgets (lanes, lifelines, series, stages) live in each type's entry in `diagram-types.md` or `types/<type>.md` and take precedence when tighter.

## Focal rule

The preset `accent` slot (`palette.accent` in the active style preset) marks the 1 or 2 cells the reader should look at first: the component being changed, the bottleneck, the headline path. Everything else uses its role colour. Accent on 5 cells erases the signal; if you are tempted to accent 4 things, you have not decided what is focal yet.

The built-in `default` preset maps `gateway → accent`. When gateways are not the focus, map them to `primary` for this diagram so the accent budget goes to the focal cells.

## Universal anti-patterns

These make any diagram type look generated rather than designed:

| Anti-pattern | Fix in draw.io terms |
| --- | --- |
| Drop shadows (`shadow=1`) | Remove the key; borders carry the shape. |
| Legend placed among the nodes | Put the legend container below or beside the diagram, outside every routing corridor (see `xml-authoring.md` legend pattern). |
| Edge label drawn straight on the line | Add `labelBackgroundColor=#ffffff` (or the page background) to the edge style so the stroke does not bleed through the text. |
| The same box for every role | Use the role shapes and palette slots from the preset (`shapes`, `roles`): cylinders for stores, dashed for external, `swimlane` for groups. |
| Diagonal edges between off-axis nodes | Use `edgeStyle=orthogonalEdgeStyle`, align centres, or add waypoints; a straight edge only when both ends share x or y. |
| Several edges on one attach point | Give each edge its own port at `k/(N+1)` along the side (`exitX`/`entryX`), or run `scripts/edgeports.py`. |
| Accent on every "important" cell | Apply the focal rule above. |
| Vertical text on edges | Keep edge labels horizontal and short (about 14 characters). |

## Plan line before drawing

Before authoring XML, state in one line: the diagram type, the audience, and what the budget forces out. Example: "Architecture for the on-call team; 8 nodes; the three batch jobs collapse into one 'Batch' node, details on page 2." If the user is reachable they can redirect before you draw; if not, proceed and repeat the line in the report.

## Pre-output checklist

Run after validation and before the first export:

- [ ] Plan line stated: type, audience, planned cuts.
- [ ] A table or paragraph would not do the same job.
- [ ] Remove test run: no node, edge, or label left that can go.
- [ ] Within the complexity budget, or split into overview and detail pages (or exempt as a source-backed import).
- [ ] `accent` on at most 2 cells, and those are the focal ones.
- [ ] Legend lists every role used and nothing else, outside the node area.
- [ ] No `shadow=1`; every labelled edge has `labelBackgroundColor`.
- [ ] Edges orthogonal; no two edge ends share one attach point.
- [ ] `validate.py --strict` is clean.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
