# Gantt

## Best for

Project plans and roadmaps: tasks with explicit start and end dates, grouped into phases, where the reader needs to see overlap, parallel tracks, and milestone order at a glance.

Prefer Schedule network for durations, critical path, and float, and Timeline for point events. For live data, Mermaid `gantt` computes the bars from dates; this template draws them by hand.

## Layout conventions

- A left label column (task names, `text;fontStyle=1;fontSize=13;`) and a time area to its right with one 60px column per week; month names centred above their weeks over a hairline rule.
- Week gridlines are free-standing edges drawn first (`strokeColor=#666666;opacity=20;`), month boundaries dashed, so the phase zones sit on top of them.
- Each phase is a container (`rounded=1;fillColor=#f5f5f5;strokeColor=#666666;opacity=60;container=1;`) holding its uppercase phase label, its task names, and its bars as children, so nothing overlaps at one level.
- Rows are 40px; each bar is 20px high, centred in its row, `rounded=1;fillColor=#dae8fc;strokeColor=#6c8ebf;`, width = weeks x 60px.
- One focal bar (the critical gate or key deliverable) in `fillColor=#ffe6cc;strokeColor=#d79b00;` with its task name in `#d79b00`.
- Dates stay on the axis, not in bar labels. Bottom legend: focal gate, task, phase.

## Budget

At most 12 tasks and 5 parallel tracks per phase, exactly one focal bar. Beyond that split into sub-plans or collapse to phase level.

## Anti-patterns

- Start and end dates written in the bars.
- Every bar with the same weight, so the critical task does not stand out.
- Dependency arrows between bars in a first version; add them only when essential.
- More than 12 tasks on one chart.

## Templates

- `templates/gantt.drawio` (vertex budget: 30): Discovery, Design, and Launch phases over April to June, seven tasks, with the Design review gate focal.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
