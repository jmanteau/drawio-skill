# Process

## Best for

Sequential business processes with several actors where the reader must see who does what, which payload enters and leaves each step, and which tool is used: responsibility audits, data-quality gate reviews, cross-divisional handoff maps, end-to-end workflow documentation.

Prefer Swimlane when payloads and tools do not matter, Service blueprint when the claim is onstage versus backstage, and Steps when there is only one actor.

## Layout conventions

- One `swimlane;horizontal=0;startSize=120;` lane per actor, stacked top to bottom, nodes as children of their lane. Step columns are 200px wide; a rounded chip per column above the lanes reads `N · STEP`.
- A node is `rounded=1;arcSize=6;verticalAlign=top;` 160x100 holding a bold title, `input → output`, and the tool in italics. Child chips: a lane code (CUS, SUP) top left, the input data chip bottom left, the output data chip bottom right. Data chip colours are categorical: DB `primary`, LS `success`, FL `danger`, TB `warning`, WB `secondary`.
- Empty cells stay empty: no placeholder box when an actor skips a step.
- Edges are unlabelled orthogonal connectors: exit the right side, enter the top (destination below) or bottom (destination above); same-lane neighbours connect right to left. No diagonals and no exit from the top or bottom.
- Focal rule: one focal step chip and one focal node (the one receiving the critical handoff) in `accent`, plus accent strokes on the edges into and out of it.
- Legend strip below the lanes: DATA TYPE swatches with "LEFT IN · RIGHT OUT", and FLOW samples for critical and sequential handoffs. Orchestration triggers, when used, are dashed.

## Budget

At most 6 lanes and 12 steps, 2 data chips per node, 0 labelled arrows by default. Above that, split into an overview and a detail diagram.

## Anti-patterns

- Placeholder boxes in empty cells.
- Diagonal arrows or left-side entry on a vertical handoff.
- More than one focal step or focal node.
- Edges recoloured to match a node's concern colour; connectors follow topology, only the focal pair is accented.

## Templates

- `templates/process.drawio` (vertex budget: 60): order fulfilment across Customer, Support, Warehouse, and Finance in eight steps, with Allocate focal, data chips, and a legend strip.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
