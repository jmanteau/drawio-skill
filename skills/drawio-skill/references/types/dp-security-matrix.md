# DP security matrix

## Best for

Showing what each role or AD group may do on each data platform component: one row per component, one column per role, one access level per cell. Use it to review least privilege, onboard a new team, or mark the one access rule that matters most (an external boundary, a risky grant).

Prefer a sequence or process diagram to show how permissions are granted, and an architecture diagram to show how components connect. The matrix shows what, not how.

## Layout conventions

- A grid of touching-free cells with 10px gaps: a white corner cell (`Component` / `vs. AD group`), one dark header per role (`rounded=1;fillColor=#333333;strokeColor=#333333;fontColor=#ffffff;`, name bold plus the group id in small type), and one row per component (bold name cell plus a monospace code cell such as `S3`, `SQL`).
- Closed level vocabulary, one palette role each: Admin `secondary` (bold), Write `success`, Read `primary`, None white with a dashed `#666666` stroke and grey text.
- Exactly one focal cell: `fillColor=#ffe6cc;strokeColor=#d79b00;fontColor=#d79b00;strokeWidth=2;`, with a short qualifier under the level (`shared dashboards`).
- No edges: the matrix is value-driven. A legend strip below a free-standing rule lists every level swatch and the focal one.

## Budget

At most 6 roles and 14 components; exactly one focal cell. Above that, split into two matrices (human roles vs service accounts, or storage vs compute).

## Anti-patterns

- More than one focal cell, or tinting a whole row or column: the signal collapses.
- Connectors between cells; arrows belong in integration or process diagrams.
- Free-form levels beyond Admin, Write, Read, None, or using None to mean "unknown".
- Using the matrix to document how a permission is granted.

## Templates

- `templates/dp-security-matrix.drawio` (vertex budget: 60): five components by five roles, with External Partner read access to the BI tool focal and a level legend.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
