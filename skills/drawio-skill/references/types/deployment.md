# Deployment

## Best for

Where the software actually runs: hosts, VMs, pods, and managed services placed inside environment or network-boundary zones, with replica counts and versioned artifacts. Architecture answers "what talks to what"; deployment answers "what is installed on which host, in which zone, at how many replicas".

If no placement decision is visible (no zone boundary, no replica count, no version that matters), use Architecture instead.

## Layout conventions

- Three nesting levels as containers. Zone: `rounded=1;dashed=1;fillColor=#f5f5f5;strokeColor=#666666;` with an uppercase label top-left (`align=left;verticalAlign=top;`). Infrastructure node: a child of the zone whose value is the type tag (`POD`, `VM`, `MANAGED`, `CDN`) in 9px grey over the bold host name, `verticalAlign=top`. Artifact chip: a 30px-high neutral child of the node, name left-aligned, with the version as a right-aligned text child of the chip.
- A node running N copies carries an `xN` badge as a child in its top-right corner; never draw one node per replica.
- Network paths are orthogonal edges labelled with protocol and port (`HTTPS:443`), `labelBackgroundColor=#ffffff`. Cross-zone paths use `strokeColor=#6c8ebf;strokeWidth=2;`, in-zone paths `#666666`, replication or async paths dashed `dashPattern=5 4`.
- At most 2 accent elements: the single point of failure or the new piece (here the RDS primary and its replication path).
- Managed and CDN nodes use the `secondary` or `neutral` role; standbys stay neutral.

## Budget

At most 3 zones, 6 infrastructure nodes, 9 artifact chips, 8 network paths, and 2 accent elements. Over budget: one diagram per environment.

## Anti-patterns

- Redrawing the logical architecture with hostnames bolted on.
- Zones that are layout groupings rather than real environment or network boundaries.
- Artifact chips without a version tag, or unlabelled network paths.
- Mixing two environments in one diagram without a zone that separates them.

## Templates

- `templates/deployment.drawio` (vertex budget: 40): edge, prod / eu-west-1, and data zones; Cloudflare, ingress, app (x3, with an OTel sidecar), and an RDS primary focal replicating to its standby.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
