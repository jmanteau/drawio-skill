# Loop

## Best for

Reinforcing cycles, flywheels, feedback loops, and operating loops: anything where the last step feeds the first and one shared hub accumulates state. The reader sees both motions at once: work advances clockwise around the ring while each pass writes durable state back to the centre.

Prefer Flowchart when the path ends or branches toward an outcome, and Cycle when the centre accumulates nothing. The dashed write-back spokes are the defining signal; without them the figure is only a circular process.

## Layout conventions

- Stations at equal `360/N` angles on one circle, starting at the top: `rounded=1;whiteSpace=wrap;fillColor=#ffffff;strokeColor=#333333;` with a bold name and one short sublabel.
- One hub in the centre, slightly larger than a station and the only dark element: `fillColor=#333333;fontColor=#ffffff;`. It holds accumulated state (memory, standards, policy), never a seventh step.
- Ring flow is clockwise `curved=1` edges, each with one waypoint on the circle between its two stations, solid `#666666`, arrowhead at the destination. This is a documented exception to orthogonal edges.
- Write-back spokes are straight (`edgeStyle=none`), dashed (`dashPattern=5 4`), pointing inward, pinned at distinct hub points (`k/(N+1)` per hub side). Spoke labels are uppercase, with `labelBackgroundColor=#ffffff`.
- When a station side carries a ring end and a spoke, pin them at 1/3 and 2/3.
- At most one focal station in `accent`.

## Budget

3 to 8 stations, one hub, one spoke per station, at most 2 spoke labels. More than 8 stations: split into an overview and a detail.

## Anti-patterns

- Two hubs: that is two systems, draw two diagrams.
- Solid spokes; they read as primary flow.
- Ring connectors crossing the hub, or ring segments mixing arcs and orthogonal routes.
- A cycle that never actually returns; use Flowchart and show the real endpoint.

## Templates

- `templates/loop.drawio` (vertex budget: 10): six-station operating loop (Capture, Research, Decide, Act, Measure, Learn) around a Shared memory hub, with Decide focal and SIGNALS and OUTCOMES spoke labels.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
