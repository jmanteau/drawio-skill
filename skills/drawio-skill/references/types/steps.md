# Steps

## Best for

A short ordered sequence where the order is the claim and each stage needs a number, a title, and one brief explanation: methods, playbooks, onboarding paths, launch checklists, "how it works" explainers.

Prefer Timeline when spacing encodes elapsed time, Flowchart when the route branches, Swimlane when ownership and handoffs matter, and Process when each stage exposes actors, tools, or payloads. Steps has one rail, no branches, no time scale, and no lanes.

## Layout conventions

- One horizontal rail across the page, one equal segment per stage (220px wide for 3 to 5 stages, 180px for 6, 160px for 7), 50px high. Segments are `rounded=0;fillColor=#f5f5f5;strokeColor=none;`.
- Each stage has an 80x80 medallion centred on its segment: `ellipse;aspect=fixed;fontStyle=1;fontSize=16;fillColor=#ffffff;strokeColor=#333333;` with the two-digit number as its value. The rail segment is split into a left and a right half that touch the medallion, so no shape sits on another.
- Title below the rail (`text;fontStyle=1;fontSize=14;`), then a description of at most two short lines (`text;fontSize=12;fontColor=#666666;`), both centred on the stage.
- No edges: the rail already says "next". Arrowheads between segments duplicate the layout.
- Exactly one focal stage: its rail halves use the `accent` fill (`#ffe6cc`, no stroke), its medallion `fillColor=#ffe6cc;strokeColor=#d79b00;fontColor=#d79b00;`, and its title `fontColor=#d79b00`.
- Legend as a bottom strip only when the focal stage needs explaining: a neutral and an accent swatch, plus the note "Equal spacing shows order, not elapsed time."

## Budget

3 to 7 stages, exactly one focal. Descriptions at most two lines of about 26 characters; rewrite long copy rather than shrinking the font.

## Anti-patterns

- A different colour per stage with no categorical meaning: it turns sequence into legend-reading and breaks the focal rule.
- Using Steps for dated events, branching decisions, actor handoffs, or feedback loops.
- Paragraphs under each stage; two short lines is the ceiling.
- Arrows between adjacent segments.

## Templates

- `templates/steps.drawio` (vertex budget: 40): five stages (Frame, Research, Synthesize, Decide, Ship) with Synthesize focal and a bottom legend.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
