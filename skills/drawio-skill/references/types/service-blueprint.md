# Service blueprint

## Best for

How a service actually runs across a few stages: what the customer does, what they can see, and what stays hidden. The line of visibility is the load-bearing element. Use User journey for sentiment, Swimlane when handoff arrows are the claim, and Kanban for a state census.

## Layout conventions

- Stages as equal columns (200px on a 220px pitch) after a 130px left margin, each headed by a `STAGE n` eyebrow over the stage name. Layer labels right-aligned in the left margin, horizontal, never rotated.
- Layers top to bottom: physical evidence (optional, 50px, dashed `fillColor=none;strokeColor=#666666;`), customer and frontstage (60px, `fillColor=#ffffff;strokeColor=#333333;`), backstage and support (backstage 60px, support optional 50px, neutral `fillColor=#f5f5f5;strokeColor=#666666;` so the band below the line reads as hidden work).
- Three free-standing lines in the 20px gaps: line of interaction (customer/frontstage) and line of internal interaction (backstage/support) at 1px `#666666`; the line of visibility (frontstage/backstage) heavier, `strokeColor=#333333;strokeWidth=3;`.
- One cell per stage per layer, one line of text plus an optional second line for a system or wait (`dunning-job · 4h`). An empty required cell prints `—`.
- No edges: stage order is the sequence.
- At most one focal cell, usually at or below the visibility line: `fillColor=#ffe6cc;strokeColor=#d79b00;fontStyle=1;`.
- Legend strip: visibility line, backstage layer, focal cell.

## Budget

4 to 6 stages, 3 required layers (customer, frontstage, backstage) plus 2 optional ones, at most two lines per cell, at most one focal cell.

## Anti-patterns

- No visibility line, or a line in the wrong gap.
- Arrows crossing layers: that is a swimlane.
- Accent on every failing cell; one focal cell, the rest is census.
- Empty required cells with no `—` mark.

## Templates

- `templates/service-blueprint.drawio` (vertex budget: 50): trial billing in five stages and five layers with the dunning-job timeout as focal cell.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
