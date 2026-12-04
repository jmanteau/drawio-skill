# Packet structure

## Best for

Answering which named fields occupy which bit positions in a fixed-width header. A shared bit-boundary ruler, contiguous field cells, and absolute row offsets make the layout readable without guessing from label length. Use supplied offsets and widths; if the schema is illustrative, say so visibly.

Prefer an ER or table diagram when the fields are variable-length records rather than bit positions.

## Layout conventions

- One fixed scale for every row (the template uses 30px per bit, 32 bits per row).
- The ruler is a free-standing edge with free-standing tick edges at labelled boundaries (0, 8, 16, 24, 32) and small monospace `text` labels above them; thin the labels on a dense ruler, never change the scale.
- Each field is a `rounded=0;align=left;fillColor=#ffffff;strokeColor=#333333;strokeWidth=2;` cell whose width is its bit count times the scale. Fields in a row touch edge to edge, never overlap, and leave no gap.
- The field value holds the name and, in small monospace, the bit range and size ("8-23 / 16b").
- Row offset labels (0, 32) sit left of each row, right-aligned.
- At most one focal field, stroked `strokeColor=#d79b00`; highlighting never replaces offsets or sizes.
- A caption below says whether the schema is illustrative and its total size.

## Budget

At most 6 fixed-width rows and 9 field cells in one overview; at most one focal field.

## Anti-patterns

- Widening a field or shrinking its label to make a long name fit; abbreviate and explain instead.
- Field widths that do not match their bit counts.
- A ruler whose scale differs from the rows.

## Templates

- `templates/packet-structure.drawio` (vertex budget: 20): an illustrative 64-bit frame (Version, Flags, Length, Kind, Sequence) with Kind focal.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
