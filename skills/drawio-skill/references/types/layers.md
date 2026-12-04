# Layers

## Best for

Layer stacks: OSI model, CSS cascade, context hierarchy, tech stacks, abstraction layers, memory hierarchy.

## Layout conventions

- 4 to 6 full-width bands (same x, same width, 70px high) stacked with no gap. Each band is a `container=1;collapsible=0;` rectangle, `fillColor=#ffffff;strokeColor=#666666;`.
- Inside each band, as children: the index tag (`L3`) at the far left (small bold `#666666`), the layer name (bold 15px) left of centre, the note right-aligned in `#666666`.
- A direction indicator on the left margin outside the stack: a free-standing edge with `endArrow=block` between two small labels (`ABSTRACTION` at the top, `SILICON` at the bottom).
- One focal layer with the `accent` fill and stroke, and its tag in `#d79b00`; a short focal note below the stack explains why.

## Budget

4 to 6 layers, one focal layer, a note of at most about 8 words per layer.

## Anti-patterns

- Layers that are not hierarchical; use Swimlane or Architecture.
- Skipped numbering (L5, L3) without explanation.
- A different colour per layer: the hierarchy becomes invisible.
- Uneven layer heights without a reason.

## Templates

- `templates/layers.drawio` (vertex budget: 30): five layers from UI surface (L5) to Model weights (L1), with Agent harness focal and a focal note.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
