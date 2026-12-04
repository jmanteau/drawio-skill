# High-level

## Best for

End-to-end data stack overviews (ingestion, storage, query, analytics, visualization) deployed on a container orchestrator such as Kubernetes, ECS, or Nomad. A phase chevron banner sets the columns; every component sits under the phase it belongs to.

Prefer DP integration when the question is which surfaces the platform exposes and over which protocol, Deployment when hosts, replicas, and versions matter, and Architecture when there is no phase axis.

## Layout conventions

- Phase banner across the top: one 240x40 `shape=step;perimeter=stepPerimeter;fixedSize=1;size=15;` per phase, touching, fills alternating `primary` and `neutral`; the last phase is a plain rectangle.
- External sources sit in a dashed container on the left (`dashed=1;fillColor=none;strokeColor=#666666;`, value `SOURCES` at the top); the cluster is a solid neutral container whose value (`Kubernetes`) is aligned bottom-left.
- The orchestration bar is a full-width neutral child at the top of the cluster; its triggers are dashed edges leaving its bottom at the x of each target's centre, entering the target's top.
- Component nodes are 180x80 rounded rectangles centred under their phase; the value carries the role tag (`COLL`, `STORE`) in 9px grey, the bold name, and a 10px grey subtitle, so the node is one cell.
- Exactly one focal node (the storage hub) with the `accent` fill and stroke; edges touching it use `strokeColor=#d79b00;strokeWidth=2;`, other edges `#666666`, read-back edges dotted.
- Cross-cutting concerns (identity, observability) are full-width bars below the cluster that emit no edges; identity may use the `danger` role. With cross-cutting bars, a right strip of vertical steps (`direction=south;horizontal=0;`) names each concern.
- Data flows left to right: sources exit right and enter the ingestion node's left or bottom side at distinct points.

## Budget

At most 5 phases, 4 sources, 8 cluster components, 1 orchestration bar, 3 cross-cutting bars, and exactly one focal node. More sources or phases: split the diagram.

## Anti-patterns

- A component placed off its phase column: the banner then lies about the stack.
- Edges drawn from cross-cutting bars or vertical chevrons; they are context, not data paths.
- More than one focal component, or accent colour on edges that do not touch the focal node.
- Vendor logos in place of names and roles.

## Templates

- `templates/high-level.drawio` (vertex budget: 30): five phases, four external sources, NiFi, Trino, MinIO focal, Data Modeling, Dashboards, Airflow bar, and an identity footer.
- `templates/high-level-vertical.drawio` (vertex budget: 40): the same stack with Orchestration, Security, and Observability as a right-side vertical strip, identity and monitoring bars, and a query read-back path.
- `templates/datalake.drawio` (vertex budget: 30): unclustered five-phase data stack (sources, ingest, MinIO data lake focal, Trino and StarRocks, BI and notebooks) with a batch write-back path.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
