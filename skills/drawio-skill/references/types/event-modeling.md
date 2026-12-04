# Event modeling

## Best for

How commands, the domain events they produce, and the read models those events project relate across ordered business stages. The horizontal axis is scenario order, not measured time. Use Sequence for actor lifelines and replies, Data flow for movement between systems, Timeline for dated occurrences.

## Layout conventions

- Numbered stages left to right (340px columns on a 370px pitch), each headed by a bold `01  SUBMIT` title over a 2px free-standing rule.
- Three fixed lanes with a left label and a full-width hairline: `COMMAND`, `EVENT`, `READ MODEL`. Within a stage the command sits above its event, the read model below.
- Role boxes are `rounded=1;align=left;spacingLeft=16;` with the id on the first line and the bold name on the second: commands `fillColor=#dae8fc;strokeColor=#6c8ebf;` (imperative name), events `fillColor=#ffffff;strokeColor=#333333;` (past tense), read models `fillColor=#f5f5f5;strokeColor=#666666;`.
- Links are vertical orthogonal edges pinned at bottom-centre to top-centre, `endArrow=open`, labelled `emits` and `projects` with `labelBackgroundColor=#ffffff`. Draw a link only when the source names it; label an unknown link as a gap.
- One focal stage at most: its title and rule in `#d79b00` and its event `fillColor=#ffe6cc;strokeColor=#d79b00;`.
- Footer note saying the flow is illustrative and that position is order, not duration.

## Budget

At most 6 stages, one command, one event, and one read model per stage in an overview; split richer scenarios into overview and detail pages. At most two accent uses.

## Anti-patterns

- Commands and events in the same lane, or an event named as a future instruction.
- Stage spacing presented as measured duration.
- A producer-broker-consumer flow renamed as event modeling with no commands or projections.

## Templates

- `templates/event-modeling.drawio` (vertex budget: 20): three stages (Submit, Publish, Close) with emits and projects links and Publish focal.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
