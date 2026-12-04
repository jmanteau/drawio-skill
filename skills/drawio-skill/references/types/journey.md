# User journey

## Best for

What one persona does across the stages of an experience and how it feels at each one. The sentiment curve is the load-bearing element: if you cannot name a sentiment for every stage, use Process or Timeline instead. Use Service blueprint when the question is frontstage versus backstage, not feeling.

## Layout conventions

- Stage columns 200px wide on a 220px pitch after a 120px left margin. Each header is an eyebrow (`STAGE 1`, `text;fontSize=10;fontColor=#666666;`) over the stage name (`text;fontStyle=1;fontSize=14;`).
- Sentiment band under the headers: up to three free-standing hairlines (`HIGH`, `NEUTRAL`, `LOW`, 80px apart, `strokeColor=#f5f5f5;strokeWidth=2;`) with right-aligned level labels in the left margin. Never rotate them.
- One 20x20 `ellipse;aspect=fixed;` dot per stage on its level line, joined by straight `endArrow=none` edges pinned at the dots' sides (`exitX=1;exitY=0.5` to `entryX=0;entryY=0.5`). The curve is data, so it is straight-segmented rather than orthogonal.
- Content rows below, separated by full-width hairlines: `ACTIONS` (one short line per stage) and `TOUCHPOINTS` (`fontSize=11;fontColor=#666666;` in a monospace font); an optional third row for a metric or owner.
- Pain markers: `rounded=1;dashed=1;fillColor=#ffe6cc;strokeColor=#d79b00;fontColor=#d79b00;` tags stacked under the trough stage's action, at most two.
- Legend strip at the bottom: sentiment curve, trough stage, pain marker.

## Budget

At most 6 stages, 3 content rows, 5 named sentiment levels (never numeric), 2 pain markers. Exactly two accent elements: the trough dot with its incoming segment, and the pain markers.

## Anti-patterns

- No sentiment curve, or a numeric 0 to 100 sentiment axis.
- More than one persona or more than 6 stages on one map; split it.
- Pain markers on every stage: nothing is focal any more.
- Emoji as sentiment markers or vertical row labels.

## Templates

- `templates/journey.drawio` (vertex budget: 40): trial to paid in five stages (Sign up to Upgrade) with the trough at Hit the limit and two pain markers.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
