# Dependency graph

## Best for

What depends on what among packages, modules, or services, when fan-in and cycles make a tree wrong: monorepo package graphs, service dependencies, build order. The arc diagram variant fits a handful of packages when a skip-layer import is the story.

Prefer Tree when every node has one parent and there are no cycles. Above about 15 nodes, lay out with `autolayout.py`.

## Layout conventions

- Ranked rows by dependency depth: rank 0 (nothing depends on it) at the top, 180px apart, with `RANK n` labels on the left. Forward edges point down, or run horizontally within a rank.
- Nodes are rounded cards (`rounded=1;arcSize=8;`) with the bold name and a monospace path; two child chips, the kind (`APP`, `SVC`, `PKG`, `EXT`) top left and the fan-in badge (`2 IN`) top right.
- Internal packages white with a `#333333` stroke, leaves `#f5f5f5`, external packages `#f5f5f5` with a dashed `#666666` stroke and the version as sublabel.
- Orthogonal edges with pinned, spread ends (k/(N+1)); route around the outside rather than across a node.
- At most one cycle: the back-edge dashed (`dashPattern=5 4`) in the accent stroke with a `CYCLE` label. The two nodes it touches keep their normal style.
- Arc diagram: nodes as small circles on one free-standing rail, names below; each import is a `curved=1` edge with two waypoints above its ends, height 40px per seat skipped, pinned at distinct top points so nested arcs never cross. The longest skip is the focal arc in `accent`.

## Budget

At most 9 nodes, 14 edges, 4 ranks, 1 highlighted cycle, 2 accent elements. Over budget, collapse a leaf cluster into one aggregate node (`+6 leaves`) and say so in a caption. Arc diagram: about 7 to 10 nodes on the rail.

## Anti-patterns

- A dependency graph for data that is a tree.
- Forward edges pointing upward, or more than one highlighted cycle.
- Omitting the fan-in badges, which are the reason to use this type over a tree.
- One node per file instead of per package or service.

## Templates

- `templates/dependency.drawio` (vertex budget: 40): a monorepo of two apps, services, and packages over four ranks with the utils to shared-types cycle.
- `templates/arc-diagram.drawio` (vertex budget: 20): seven packages on a rail with Checkout to Auth as the five-seat focal arc.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
