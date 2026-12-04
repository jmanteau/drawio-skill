# Heatmap

## Best for

Cross-tabulated data where one row by column combination stands out from the field: CI failure rate by service and sprint, ticket volume by team and week, a confusion matrix. Prefer bars when the reader must compare exact values, and a line chart when the story is a trend.

Values are drawn, not data-bound; for live data use Mermaid `xychart` or a charting tool.

## Layout conventions

- One `rounded=0;strokeColor=none;` cell per row and column, 120x60 with a 10px gap; the value is the cell's own text (`12%`), so no label sits on a cell.
- Value shades come from palette fills in one ramp: `#f5f5f5` (low), `#dae8fc` (middle), `#6c8ebf` (high, with `fontColor=#ffffff`). Bins are monotone in the value; state their bounds in the legend.
- Exactly one focal cell in the accent (`fillColor=#ffe6cc;strokeColor=#d79b00;fontColor=#d79b00;`); it is the editorially focal cell, not automatically the maximum, and it is excluded from the ramp. Its value and a one-word reason are its own text.
- Row labels right-aligned in the left gutter, column labels centred above each column, axis titles as bold muted `text`.
- Legend below the grid: LOW, the ramp swatches with their bounds as values, HIGH, then the focal swatch with its stated value, and a note naming any exclusion.

## Budget

3 to 7 rows and 3 to 8 columns (cells at least 80px wide); one focal cell; at most 4 ramp steps.

## Anti-patterns

- A hue per row or column: hue says "which", the ramp says "how much".
- A diverging two-hue ramp for unsigned rates or counts.
- More than one accent cell.
- Rows or columns dropped because they spoil the pattern; name every included row and note exclusions.

## Templates

- `templates/heatmap.drawio` (vertex budget: 60): CI failure rate for 5 services over 6 sprints, payments S4 regression focal, three-step ramp legend.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
