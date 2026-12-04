# Unit grid

## Best for

One bounded whole counted in equal, discrete units out of 100 (a waffle chart): completion, capacity, survey responses, inventory, a checklist, when the reader needs the exact count.

Prefer a bar chart for category-by-category comparison, a treemap for a part-of-whole with unequal pieces, and a line chart for change over time. Rows and columns carry no meaning here.

## Layout conventions

- A 10 by 10 grid of 100 touching 30x30 cells, ids `unit-00` to `unit-99` in reading order (left to right, top to bottom). Each cell is `rounded=1;arcSize=12;strokeColor=#ffffff;strokeWidth=3;`: the white stroke draws the gutter, so cells touch without overlapping.
- Completed cells `fillColor=#333333`, remaining cells `fillColor=#f5f5f5`; at most one completed cell is the editorial focal cell, `fillColor=#d79b00`, same size. To change the value, restyle cells from `unit-NN` onwards; never resize or merge cells.
- The exact count sits beside the grid: an eyebrow title, a large percentage (`fontSize=40;fontStyle=1;`), and "64 complete · 36 remaining". Update all three with the cells.
- Legend strip below a free-standing rule: completed, remaining, and focal swatches (the focal one labelled as editorial emphasis, not a special unit), and a source note stating the unit ("ONE CELL = ONE CHECK").
- The grid must read in greyscale; the count, not the colour, carries the value.

Values are drawn, not data-bound; for live data use Mermaid `xychart` or a charting tool.

## Budget

Exactly 100 cells, one count, at most one focal cell, one legend, one source note. Never round a fractional result without saying the display is rounded.

## Anti-patterns

- Partial, merged, oversized, or differently shaped cells.
- Rainbow status fills, gradients, or more than one accent cell.
- A denominator other than 100, or rows and columns used as categories.
- Filling in a non-reading order without explaining it.

## Templates

- `templates/unit-grid.drawio` (vertex budget: 110): release gate at 64 of 100 checks complete, with check 64 as the focal cell and a bottom legend.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
