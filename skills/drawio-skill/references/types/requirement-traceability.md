# Requirement traceability

## Best for

Answering which requirements come from a source, have a design element that satisfies them, and have a test or inspection that verifies them. The fixed source, requirement, design, verification columns make an absent link visible. Use it only when the IDs and relationships come from supplied sources; an illustrative example must say so.

Prefer a table when the trace is many-to-many, and Flowchart when the question is a process rather than coverage.

## Layout conventions

- Four column headers (SOURCE, REQUIREMENT, SATISFIED BY, VERIFIED BY) as bold `text` cells in `fontColor=#666666`, with a free-standing rule edge under them.
- One row per requirement; each cell is a card (`rounded=1;arcSize=4;align=left;verticalAlign=top;spacingLeft=16;fillColor=#ffffff;`) with the ID in bold, the title in bold, and the relation in small caps ("DERIVED FROM SRC-01", "SATISFIES", "VERIFIES").
- Source and requirement cards use `strokeColor=#666666`; linked design and verification cards use `strokeColor=#6c8ebf;strokeWidth=2;`.
- Position carries the link: cards of one row share a y, so no edges are drawn.
- At most one focal cell, the gap: `fillColor=#ffe6cc;strokeColor=#d79b00;` with the text naming the condition ("OPEN GAP", "NO VERIFICATION"), so colour is never the only signal.
- A footer rule and caption saying the trace is illustrative and how many gaps it has.

## Budget

At most 6 requirement rows, each with one primary design link and one primary verification link; at most one focal row. Split complex many-to-many data into an overview and a detail, or use a table.

## Anti-patterns

- Drawing an empty cell for a gap; the gap card must name the missing link.
- Shrinking text to fit more rows.
- Inventing IDs or links that the sources do not supply.

## Templates

- `templates/requirement-traceability.drawio` (vertex budget: 20): three requirements traced from a review brief to design and verification, with one open verification gap.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
