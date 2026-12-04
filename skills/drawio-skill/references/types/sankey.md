# Sankey

## Best for

Showing where a quantity goes as it splits and merges across three stages: CI compute budgets, volume flows, cost or headcount allocation. Band thickness carries data; if the reader does not need to compare magnitudes, use Process or a funnel instead. A single narrowing quantity with no splits or merges is a funnel, and a sequence where nothing varies in thickness is a Process.

## Layout conventions

- Exactly 3 stage columns, left to right. Above 3 stages, split into two linked diagrams.
- Nodes are vertical bars 10px wide: `rounded=0;strokeColor=none;fillColor=#333333;`. Height is the quantity times one px-per-unit constant for the whole diagram (the template uses 0.025 px per minute). Each column's bar heights sum to the same total.
- Flows are edges between bars whose `strokeWidth` is the flow amount times the same constant: `edgeStyle=orthogonalEdgeStyle;curved=1;rounded=0;endArrow=none;startArrow=none;strokeColor=#666666;opacity=20;`. Pin each end with `exitX=1;exitY=<f>` and `entryX=0;entryY=<f>`, where `f` is the centre of the flow's own offset range within the bar, so no two flows share an attach point and a bar's flows sum to its height.
- No arrowheads: direction is the left-to-right column order.
- One focal path in the `accent` stroke (`strokeColor=#d79b00;opacity=45;`); it may span several ribbons and still counts as one focal element. Write its edges after the ordinary ones so they paint on top, and write the bars after all edges.
- Order nodes within each column so ribbons keep a consistent top-to-bottom sequence and cross as little as possible; flows must not pass through unrelated bars.
- Labels are the bar's own value (bold name, quantity below in 9px `#666666`): column 1 `labelPosition=left;align=right;`, column 2 `verticalLabelPosition=top;verticalAlign=bottom;` in the gutter above the bar (leave at least 40px between bars), column 3 `labelPosition=right;align=left;`.
- Column headers: short uppercase eyebrows above each column. Legend as a bottom strip: ordinary band, focal band, node bar, plus an italic note with the editorial read.
- Values are drawn, not data-bound; for live data use Mermaid `sankey` or a charting tool.

## Budget

3 stage columns, at most 8 nodes, at most 12 flows, one focal path. Fold any flow thinner than about 4px into an "other" band.

## Anti-patterns

- Bars whose height disagrees with the printed quantity, or columns that do not sum to the same total.
- Per-flow rainbow colouring; one neutral treatment plus one accent path.
- Two flows stacked on the same attach point of a bar.
- Ribbons crossing more than once; reorder the nodes instead.

## Templates

- `templates/sankey.drawio` (vertex budget: 20): a month of CI compute (12,000 minutes) split into unit, E2E, build, and lint stages and merged into passed, failed, and flaked outcomes, with the flaky-rerun path focal.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
