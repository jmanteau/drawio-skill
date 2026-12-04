# Tree

## Best for

Generic hierarchy: dependency trees, taxonomies, file trees, decision breakdowns, skill trees. Use Org chart when nodes are people, agents, or accountable owners. For hierarchical, ID-addressable block decomposition with per-block inputs, outputs, constraints, and implementation traceability, use the block decomposition template: same layout, plus an ID chip and shape data per block.

## Layout conventions

- Root at top, children in rows below; tier labels (`TIER 0 · ROOT`, `TIER 1`) as small bold `text` cells in `#666666` on the left margin.
- Nodes are `rounded=1;arcSize=12;` rectangles, 160px wide, 50 to 60px high; the name in bold and an optional sublabel in a smaller `#666666` font inside the same `value`. At most two node widths.
- Branch nodes `fillColor=#ffffff;strokeColor=#333333;`; leaves `fillColor=#f5f5f5;strokeColor=#666666;` (or let terminal position do the work).
- Connectors are `edgeStyle=orthogonalEdgeStyle;endArrow=none;strokeColor=#666666;`, from the parent's bottom (exits spread at `k/(N+1)`) to the child's top centre. Never diagonal.
- The `accent` fill on exactly one node: the root or one critical leaf, not both.
- Block decomposition: each block is an `<object>` whose attributes (`block-id`, `block-parent`, `block-name`, `block-input`, `block-output`, `block-constraint`, `block-assumption`, `block-impl`) carry the full record; the visible ID (`PAY-001-02`) is a small chip child at the block's top-left; names are noun phrases; at most one short `in → out` sublabel. Constraints and assumptions are never drawn as text.

## Budget

Root plus at most 3 tiers, at most 5 nodes per level, at most 9 nodes per page for block decomposition; split deeper trees into linked diagrams.

## Anti-patterns

- Five or more levels on one page, or skipped levels (parent joined straight to a grandchild).
- Diagonal connectors, or labels and IDs on connectors.
- The accent on both the root and a leaf.
- In block decomposition: input/output arrows between siblings (that is a dependency graph) or verb-phrase block names (that is a flowchart).

## Templates

- `templates/tree.drawio` (vertex budget: 30): Skills root, three categories (Design, Engineering, Research), five leaf skills, accent root, bottom legend.
- `templates/tree-block-decomposition.drawio` (vertex budget: 20): Payment Gateway (PAY-001) decomposed into Card Authorization, Fraud Screening, and Settlement Ledger, each with an ID chip and its record in shape data.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
