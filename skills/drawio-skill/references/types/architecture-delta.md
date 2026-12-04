# Architecture delta

## Best for

Explaining a migration, service extraction, infrastructure redesign, or integration change through two synchronized topology snapshots: which components and relationships survive, appear, disappear, change their properties, move, or reconnect.

Prefer Architecture for one snapshot, a comparison table for attribute-only differences, Sequence for requests over time, and Timeline for migration phases. A delta has exactly two states and does not establish migration order, downtime, or causality.

## Layout conventions

- Three panels in one row, read Before, Changes, After. Before and After are containers of the same size (`container=1;fillColor=#ffffff;strokeColor=#666666;`) whose value holds the panel title and the snapshot name with its version; the Changes panel between them is a neutral container holding the ledger, not a third topology.
- Copy the Before coordinates into After. Components are children of their panel, so equal local `x`/`y` means "same place"; move a retained component only when the move is the story and has a MOVED entry.
- Every component prints its stable id and status on the first line (`= storefront · UNCHANGED`, `~ api · CHANGED`), then the bold name, then a monospace attribute line. Cell ids follow `<snapshot>-<object id>` (`before-api`, `after-api`) and relationships `<snapshot>-r<n>`, labelled `r1 · HTTPS`.
- Change vocabulary is encoded by stroke and text, not colour alone: unchanged plain `strokeColor=#333333`; added `strokeWidth=3`; removed `dashed=1;dashPattern=6 4;` on a neutral fill; moved `dashPattern=1 3`; rewired edges `dashPattern=8 4`. The `accent` slot marks the changed component, the editorial focus, in both panels.
- Ledger: one text cell per (object id, change) pair, a numbered monospace header (`01 CHANGED · api`) over one line naming the difference (`Orders API v1 → v2`), then a PRESERVED line for the unchanged objects.
- Bottom strip: a swatch per change kind (`labelPosition=right`), the note "IDs persist across snapshots. Dashed and dotted strokes encode change, not protocol.", and the component, relationship, and change counts.

## Budget

At most 8 unique components, 10 unique relationships, and 8 ledger entries across the whole comparison; a retained id counts once. A component that is both changed and moved takes two ledger entries. Split larger migrations into subsystems; never drop edges to fit.

## Anti-patterns

- Two independently laid-out snapshots that manufacture apparent movement.
- A ledger entry that says only "updated" without naming the object and the difference.
- A separate bright colour per change kind, or status shown by colour alone.
- Redrawing an edge to a different component without a REWIRED entry, or using an ADDED edge to avoid explaining one.

## Templates

- `templates/architecture-delta.drawio` (vertex budget: 40): order-fulfilment migration from synchronous dispatch (v1) to a durable queue (v2), with all five change kinds, a seven-entry ledger, and a legend strip.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
