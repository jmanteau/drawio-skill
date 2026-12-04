# Wardley map

## Best for

Positioning the components of a value chain against how evolved each one is, so the reader sees what to build, what to buy, and what is about to commoditise. A strategy artefact, not an architecture diagram.

Prefer Architecture or Data flow for runtime topology. Mermaid `wardley` is a text-first alternative where the renderer supports it.

## Layout conventions

- Y axis is the value chain: "VISIBLE TO THE USER" at the top and "INVISIBLE" at the bottom as horizontal stacked `text` cells (never rotated), no numeric ticks.
- X axis is evolution, four equal bands (Genesis, Custom-built, Product, Commodity) split by three dashed free-standing edges (`dashed=1;opacity=30;`), band names in small uppercase monospace below the axis.
- Components are 20x20 `ellipse;aspect=fixed;fillColor=#ffffff;strokeColor=#333333;` with the name as their own value above the dot (`verticalLabelPosition=top;verticalAlign=bottom;`) or to its right where the space above is taken.
- Dependency links are straight, unarrowed edges (`endArrow=none;strokeColor=#666666;`, no `edgeStyle`) from a component down to what it depends on; the documented exemption from orthogonal routing, since position is the data. Ends are pinned at distinct perimeter points.
- One moving component: accent dot (`fillColor=#ffe6cc;strokeColor=#d79b00;`) plus a dashed accent arrow to the right (a free-standing edge, `dashed=1;endArrow=block;`). These two are the only accent elements.
- Bottom legend: component, dependency, evolving, and the note on what position means.

## Budget

At most 9 components, 12 dependency links, 2 movement arrows, and 2 accent elements.

## Anti-patterns

- Treating evolution as a numeric score instead of four bands.
- A component with no dependency link.
- Movement arrows pointing left, toward genesis.
- Using the map to show request flow or protocols.

## Templates

- `templates/wardley.drawio` (vertex budget: 20): an AI assistant value chain from "Answer in the flow of work" down to GPU compute and object storage, with agent orchestration evolving toward Product.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
