# Quadrant

## Best for

Two-axis positioning and prioritisation: impact vs effort, reach vs frequency, portfolio maps, 2x2 decision frames ("prioritise these 8 projects by impact vs effort").

The consultant variant frames four named futures, archetypes, or strategic options across two independent drivers (scenario planning). Use it when the reader should come away with four named bets; use the standard quadrant when the position of an item inside a cell carries meaning. Mermaid `quadrantChart` is a quick alternative when exact positions come from data.

## Layout conventions

- Standard: four touching quadrant containers (`container=1;collapsible=0;fillColor=none;strokeColor=none;`, 400x220 each). The quadrant name is a child `text` cell in the outer corner (`fontStyle=1;fontSize=11;fontColor=#666666;`). Rename a quadrant by editing that one cell; move an item by dragging it inside its container.
- Items are child `ellipse;aspect=fixed;` dots (10x10, `fillColor=#333333`) with the label in the dot's own value placed beside it: `labelPosition=right;verticalLabelPosition=middle;align=left;spacingLeft=8;`. Keep labels clear of the axes and the other dots.
- One focal item: a 20x20 accent dot (`fillColor=#d79b00`) with a bold label; its quadrant may carry the `accent` tint (`fillColor=#ffe6cc;strokeColor=none;`) as the second focal element.
- Axes are free-standing edges through the centre with `endArrow=block`; the axis labels ("HIGH IMPACT", "LOW EFFORT") are `text` cells beside the arrow tips, never on the line and never at the midpoint. Edit these four cells to change the axes.
- Consultant: four 300x170 cells (`rounded=1;arcSize=4;align=left;verticalAlign=top;spacing=16;`, `neutral` fill) with a 40px gap from the axis cross, so the axes pass between them. Each cell's value holds a numbered corner tag (`01 · REMOTE / HUMAN`, the two words matching the axis labels), a bold 16px name, and a one to three line description. Axes are double-ended (`startArrow=block;endArrow=block;strokeWidth=1.2;`) with one word beyond each tip. The focal cell uses `fillColor=#ffe6cc;strokeColor=#d79b00;strokeWidth=2;` and an accent tag.
- Legend strip below a free-standing rule: focal swatch, neutral swatch, and a note on what position or colour means.

## Budget

Standard: at most about 12 items, one focal. Consultant: exactly four named cells, exactly one focal, descriptions of at most three lines.

## Anti-patterns

- Four quadrants filled in four colours: position and label already do the work.
- Items placed on an axis line, where the quadrant is ambiguous.
- Missing axis names, or axis labels sitting on the line.
- Consultant variant with unnamed cells ("Scenario 1"), dots inside cells, or a 3x3 grid (a different diagram).

## Templates

- `templates/quadrant.drawio` (vertex budget: 30): impact vs effort with eight projects, DO FIRST focal, four quadrant names, and a bottom legend.
- `templates/quadrant-consultant.drawio` (vertex budget: 20): remote / in-person vs human / AI scenario matrix with four named futures and "Agent teams" as the headline bet.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
