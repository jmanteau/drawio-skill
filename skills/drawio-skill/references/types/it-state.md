# IT current-state

## Best for

The before picture of a modernization proposal: the legacy IT landscape grouped by phase or department (Collection, Processing, Dissemination), with pain-points flagged, file-based hand-offs labelled (CSV, XLSX, PDF, EMAIL, COPY), and pre-platform tooling visible. It shows the gap a target data-platform diagram then closes.

Prefer Architecture for the target state, Data flow when the hand-offs carry no friction story, and Swimlane when ownership of each step is the point.

## Layout conventions

- Two to four zone containers in one row, left to right in flow order: `rounded=1;container=1;fillColor=#f5f5f5;strokeColor=#666666;verticalAlign=top;align=left;` with an uppercase zone name (at most 14 characters) as the value.
- Components are children of their zone, white with `strokeColor=#333333`, a bold name and a monospace attribute line. External sources and audiences use `dashed=1`; stores use `shape=cylinder3` on the `success` slot.
- Bottlenecks (at most 2) use the `danger` slot with `strokeWidth=2`, and their problem line in `#b85450`. Do not mark every painful thing; use red text on a plain box for minor issues.
- Connectors are orthogonal and carry an uppercase format label of at most 8 characters with `labelBackgroundColor=#ffffff`. Data flows use `strokeColor=#6c8ebf`, pain-point flows `strokeColor=#b85450`; manual or external hand-offs are dashed. Fan-in edges enter one side at `k/(N+1)` and use waypoints at distinct x so their vertical runs never overlap.
- A legend strip below the zones: data flow line, pain-point line, external swatch, bottleneck swatch.

## Budget

2 to 4 zones, at most 4 components per zone and 12 overall, at most 2 bottlenecks, at most 10 connectors.

## Anti-patterns

- Flagging every component as a bottleneck, so none stands out.
- Unlabelled arrows: the file format or hand-off method is the friction being documented.
- Mixing the target platform into the current-state picture.

## Templates

- `templates/it-state.drawio` (vertex budget: 20): retail reporting landscape in Collection, Processing, and Dissemination zones, with the shared drive and reporting portal as bottlenecks.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
