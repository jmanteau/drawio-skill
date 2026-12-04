# Nested

## Best for

Hierarchy through containment: scope boundaries, trust zones, folder nesting, blast radius, inherited configuration. Outer is broader, inner is more specific.

## Layout conventions

- Each level is a container (`container=1;collapsible=0;rounded=1;arcSize=3;`) and the next level is its child (`parent=` the outer level), so moving a level moves everything inside it.
- Consistent insets: 40px left and right, 50px top (room for the label), 50px bottom (room for the file glyph).
- The level label is the container's own `value`: `align=left;verticalAlign=top;fontStyle=1;fontSize=11;`.
- Strokes step from `#666666` outside to `#333333`, then the `accent` (`#ffe6cc`/`#d79b00`) on the innermost focal level only.
- Optional `shape=note` file glyph in each level's bottom-right margin hints at scope content.
- At most two italic `text` asides; a dashed edge may tie one to the level it describes.

## Budget

3 to 5 levels (never more than 6), one accent level, at most 2 asides.

## Anti-patterns

- More than 6 levels: the content disappears inward.
- Irregular padding between levels, which reads as accidental.
- Content inside a ring that is not part of the hierarchy; use a sibling diagram.
- The accent on several levels.

## Templates

- `templates/nested.drawio` (vertex budget: 20): five levels from ~/.claude/ (global) to /project, with Project guidance focal and two asides.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
