# Org chart

## Best for

Human teams, agent teams, escalation and routing maps, role ownership: hierarchies where the reader needs to know who owns what and how to invoke them. Use Tree for generic hierarchy and Swimlane for process handoffs.

## Layout conventions

- Front door at top centre with the `accent` fill (`#ffe6cc`/`#d79b00`), the only focal node.
- Tier 1 pods `fillColor=#ffffff;strokeColor=#333333;` in one aligned row; tier 2 specialists `fillColor=#f5f5f5;strokeColor=#666666;` below.
- Each node's `value` carries a small tag (`FRONT`, `POD`), the bold name, and an invocation or scope sublabel (`@athena · route ambiguous work`) in `#666666`.
- Tier labels (`COMMAND CENTER`, `WORKSTREAMS`, `SPECIALISTS`) on the left margin, separated by free-standing hairline edges.
- Orthogonal connectors without arrowheads, parent bottom exits spread at `k/(N+1)`, entering the child's top centre.
- Gaps (not-yet-wired owners) use `dashed=1`; escalation rules and gaps go in one dashed callout strip below the chart, then the legend strip.

## Budget

At most 12 visible org nodes, 4 tiers, 5 direct reports per parent, 1 accent node, 2 side callouts. Beyond that, an overview chart plus one detail chart per pod.

## Anti-patterns

- Every person or agent as an identical box: the front door, specialists, and gaps disappear.
- Full job descriptions inside nodes; keep scope to 2 to 4 words.
- Unavailable owners drawn as active ones instead of dashed.
- Legends floating in the org area instead of the bottom strip.

## Templates

- `templates/org-chart.drawio` (vertex budget: 30): Athena front door, four pods (Growth, Content, Commerce, Systems), six specialists, a setup-gaps callout, and a legend.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
