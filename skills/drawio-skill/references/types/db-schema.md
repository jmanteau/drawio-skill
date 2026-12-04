# Database schema

## Best for

The physical shape of a subsystem's tables: SQL types, PK/FK/UQ/NN constraints, the indexes that matter, and which column references which, with the referential action on each foreign key. Use it for migration reviews, onboarding to a service's storage, and arguing about delete semantics.

Prefer the ERD (§ ERD in `references/diagram-types.md`) when the claim is about entities and cardinality rather than storage. From DDL, generate with `scripts/sqlerd.py` instead of hand-building.

## Layout conventions

- Each table is the ERD table container (`shape=table;startSize=30;container=1;childLayout=tableLayout;...;fillColor=#dae8fc;strokeColor=#6c8ebf;`) titled with its qualified name (`public.orders`), one `shape=tableRow` child per column, 30px high.
- Row value is `name: type` followed by constraint chips as plain text (`PK`, `FK`, `UQ`, `NN`); the PK row is bold (`fontStyle=1`).
- Overflow and index rows are italic: `+ N more columns` as the last column row, then one `indexes: ...` row listing only the indexes that matter to the story.
- Foreign keys run column to column: the edge source is the FK row, the target is the referenced PK row, `exitX`/`entryX` at 0 or 1 with `exitY=0.5`; two edges entering one row side are pinned at `entryY=0.33` and `0.67`. Style `edgeStyle=orthogonalEdgeStyle;startArrow=ERmany;endArrow=ERmandOne;labelBackgroundColor=#ffffff;fontSize=10;` with the referential action (`ON DELETE RESTRICT`) as the label.
- Destructive actions (`ON DELETE CASCADE`) use the `danger` stroke (`strokeColor=#b85450;fontColor=#b85450;strokeWidth=2;`).
- A non-default schema is a neutral swimlane group (`swimlane;fillColor=#f5f5f5;strokeColor=#666666;swimlaneFillColor=#ffffff;`) holding its tables.
- At most one focal table in `accent`; legend as a bottom strip explaining chips and the danger edge.

## Budget

At most 5 tables, 8 column rows shown per table, 6 FK edges, 2 accent elements. Over budget: show the subsystem, not the database, and say so in a caption.

## Anti-patterns

- Drawing every column of every table: the diagram argues about a subsystem, it is not a `\d+` dump.
- FK edges attached to the table header instead of the column rows.
- Truncating columns silently instead of writing `+ N more columns`.
- Colouring tables by schema or team without a legend; use a schema group instead.

## Templates

- `templates/db-schema.drawio` (vertex budget: 40): customers, orders, order items, products, and a billing-schema invoices table with RESTRICT and CASCADE foreign keys.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
