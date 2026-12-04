# Timeline

## Best for

Release history, project milestones, incident timelines, roadmaps, and changelogs: dated events where the spacing between them is part of the message.

Prefer Steps when only order matters, Gantt when tasks have durations, and Git graph when branches matter. Mermaid `timeline` is a text-first alternative, but it spaces periods equally.

## Layout conventions

- A horizontal baseline across the middle, drawn as a free-standing edge (`endArrow=none;strokeColor=#666666;`), with short vertical tick edges at time boundaries (start, year change, end) and their labels below in a small monospace `text` cell.
- An honest scale: a fixed number of pixels per unit (the template uses 70px per month), so unequal intervals get unequal gaps.
- Events are 20x20 `ellipse;fillColor=#333333;` dots centred on the baseline. Labels alternate above and below, joined to the dot by a 1px drop line (a free-standing edge), so neighbours never collide.
- Each label is one `text` cell: a monospace date, a bold title, and an optional one-line note, as HTML in the value.
- Major milestones (at most 2) use the accent: dot `fillColor=#ffe6cc;strokeColor=#d79b00;`, drop line `#d79b00`, and date in `#d79b00`.
- Bottom legend: event, major milestone, and the note "Spacing is proportional to real elapsed time."

## Budget

At most 8 events and 2 major milestones on one baseline; break the axis visibly or split the timeline when one region gets too dense.

## Anti-patterns

- Equal spacing for events that are not equally spaced in time.
- No tick labels, so the reader cannot tell the unit.
- Labels all on one side, colliding with each other.

## Templates

- `templates/timeline.drawio` (vertex budget: 20): five events from February 2025 to April 2026 on a month scale, with Design v3 and Schematic skill as major milestones.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
