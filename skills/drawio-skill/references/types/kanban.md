# Kanban

## Best for

A snapshot of work in progress by state: what is queued, moving, stuck, and where a WIP limit is breached. It is a state census with no connectors; if an arrow is needed, use Swimlane or Process.

## Layout conventions

- Up to 5 column containers, 240px wide on a 270px pitch, `fillColor=#f5f5f5;strokeColor=none;`. Header, WIP chip, header rule, and cards are children of the column, so nothing overlaps.
- Header: bold column name left, a rectangular WIP chip right (`rounded=0;`, never a pill) holding `n/limit` on in-process columns, a bare `n` on the queue and terminal columns. A free-standing hairline under the header.
- Cards: column width minus 10px each side, 60px tall, 10px gap; bold title over a 10px `#666666` `TICKET-ID · owner` line.
- Card states: default `fillColor=#ffffff;strokeColor=#333333;`; blocked `fillColor=#ffe6cc;strokeColor=#d79b00;dashed=1;` with a 4px `#d79b00` bar as the card's child on its left edge; waiting or external `fillColor=#f5f5f5;strokeColor=#666666;dashed=1;`; done `fillColor=#f5f5f5;strokeColor=#666666;`.
- Over-limit column: its WIP chip stroke and text go `#d79b00`.
- Legend strip: the four card states and the over-limit chip.

## Budget

At most 5 columns, 4 cards per column, 12 cards; two accent elements (the over-limit chip and one blocked card). Aggregate overflow into a count card (`+14 more`).

## Anti-patterns

- Arrows between cards.
- In-process columns without a WIP limit.
- Accenting every blocked card.
- A Done column that grows without bound; cap it and note the archive point.

## Templates

- `templates/kanban.drawio` (vertex budget: 40): platform-team board, Backlog (3), In progress (4/3, over limit, one blocked card), Review (2/3, one waiting), Done (2).

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
