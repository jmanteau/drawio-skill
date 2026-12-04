# SBGN process description

## Best for

A biological process as a bipartite species/process graph (carotenoid cleavage, a signalling cascade, a metabolic map) where each reaction is a process node, each molecule is a species node, and every arc has a role. Use it when the reader must see what is consumed, what is produced, and inside which compartment.

## Layout conventions

- One compartment as a container: `rounded=1;arcSize=2;container=1;collapsible=0;align=left;verticalAlign=top;fillColor=#f5f5f5;strokeColor=#666666;` with the compartment name (CYTOSOL) as its value. Species, processes, and arcs are its children.
- Macromolecules are rounded boxes (`rounded=1;arcSize=30;fillColor=#ffffff;strokeColor=#333333;`, 160x60) with the name in bold and the short id in monospace below.
- Processes are 40x40 squares (`rounded=0;`) labelled with the reaction id (v1 to v6).
- Bipartite: every arc joins a species and a process, never two species or two processes. Arcs are `edgeStyle=orthogonalEdgeStyle;rounded=1;endArrow=block;endFill=1;strokeColor=#333333;`, pinned, each end on its own side of a node.
- Lay out so arcs never cross: the template puts the four products on a ring around the shared substrate (B-crypto), with the other two substrates outside the ring next to their process.
- At most 2 accent elements: the focal species and its process (B-carotene and v1). Arcs stay neutral.
- Legend strip below the compartment: macromolecule, process, consumption/production arc, compartment.

## Budget

At most 7 macromolecules, 6 processes, 1 compartment, 2 source/sink glyphs, 16 arcs, and 2 accent elements. More species: split the map into an overview of the pools and one map per reaction family.

## Anti-patterns

- Joining two species directly, which skips the process and hides the reaction.
- Crossing arcs; reorder the species around the process before reaching for a bridge.
- More than one compartment in an overview figure.

## Templates

- `templates/sbgn.drawio` (vertex budget: 30): carotenoid cleavage in the cytosol, seven species and six processes, B-carotene and v1 focal, with a bottom legend.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
