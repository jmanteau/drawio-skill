# DP integration

## Best for

The integration topology of a data platform: which source systems plug in, which consumer surfaces plug out, and which protocol each one speaks. Hub and spoke wrapped in an explicit data platform layer; no phase axis.

Use it when the question is "what surfaces does this platform expose, and over what wire?"; prefer High-level when the question is how data moves through phases.

## Layout conventions

- Sources in a left column, consumers in a right column: 240x70 neutral rounded rectangles with the bold name and a 10px grey subtitle in one value.
- The platform is a container (`DATA PLATFORM` centred at the top). Inside it, rows top to bottom: full-width bars (orchestrator, neutral) and rows of surface nodes.
- At most 2 focal surfaces (here object storage and query engine) with the `accent` fill and stroke.
- Every source and consumer edge carries its protocol as a label (`REST`, `CSV`, `JDBC`, `HTTPS`) with `labelBackgroundColor=#ffffff`; edges into one side are spread at `k/(N+1)`.
- Orchestrator triggers are dashed grey edges from the bar's bottom to each node's top.
- Layer-wide services (identity, logging) are full-width bars below the platform; identity uses the `danger` role, and its `AUTH` edges are dashed into the platform's bottom.

## Budget

At most 6 sources, 6 consumers, 3 platform rows, 2 focal surfaces, and 3 footer bars.

## Anti-patterns

- Unlabelled edges: the protocol is the content of this diagram.
- Phases or time order drawn into the platform; that is a High-level diagram.
- Sources wired directly to consumers, bypassing the platform layer.
- A footer service drawn as one more node inside the platform.

## Templates

- `templates/dp-integration.drawio` (vertex budget: 30): CRM, POS exports, and an event stream into object storage and a query engine (both focal) feeding BI, notebooks, and a partner API, with orchestrator, identity, and logging bars.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
