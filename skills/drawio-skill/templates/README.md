# Starter Templates

Editable `.drawio` starters, one or more per diagram type in the selection guide at the top of `references/diagram-types.md`. Copy a template, replace the content, keep the structure. Each template's type reference (`references/diagram-types.md` or `references/types/<type>.md`) explains when to use it, its layout conventions, its budget, and its anti-patterns.

```bash
cp templates/architecture.drawio my-architecture.drawio
python3 scripts/restyle.py my-architecture.drawio --preset dark -o my-architecture.dark.drawio
python3 scripts/validate.py my-architecture.drawio --strict
```

Templates are idiomatic draw.io (containers, table shapes, palette roles), not pixel copies of the diagram-design SVG examples. Values in chart templates are drawn, not data-bound; for live data use Mermaid (`xychart`, `sankey`, `radar`) or a charting tool.

## Conventions

Every template in this directory follows these rules; `tests/test_templates.py` checks the first eight mechanically.

1. `python3 scripts/validate.py <template> --strict` reports 0 errors and 0 warnings.
2. The template's vertex count (every `vertex="1"` cell, including containers and text labels) is at most the vertex budget declared next to it in its type reference.
3. Every `fillColor`, `strokeColor`, `fontColor`, `gradientColor`, and `swimlaneFillColor` value is `none`, `#ffffff`, `#000000`, `#333333`, or a value from the `palette` in `styles/built-in/default.json`, so `scripts/restyle.py --preset <name>` re-themes it.
4. The file is listed in the selection guide in `references/diagram-types.md`, and its type reference lists it with a budget line (format below).
5. Stable semantic ids (`api`, `orders-db`, `e-api-db`); never the reserved ids `0` or `1` for content cells; ids such as `shift`, `push`, `pop`, `length` are avoided because they break the draw.io CLI export.
6. Every edge has `<mxGeometry relative="1" as="geometry"/>` (with `sourcePoint`/`targetPoint` children for free-standing lines such as axes and gridlines).
7. Uncompressed XML, one `<diagram>` page per template unless the type needs an overview and detail page, page named after the type.
8. Generated templates (`sequence*.json`) are generator input; the `.drawio` next to each is the generator's exact output.
9. Edge ends are pinned (`exitX`/`exitY`/`entryX`/`entryY`); two edges never share one attach point on a side: spread them at `k/(N+1)`.
10. Edges are orthogonal (`edgeStyle=orthogonalEdgeStyle`) unless the type's semantics need straight lines (charts, arcs, radial spokes); every labelled edge sets `labelBackgroundColor=#ffffff`.
11. Coordinates and sizes on the 10px grid. No `shadow=1`. The `accent` palette slot (`#ffe6cc`/`#d79b00`) marks at most 2 focal elements; one element may span several cells (a stage's rail halves, medallion, and title).
12. Intended overlaps (Venn sets, labels on bars, items in cells) are modelled so the validator stays clean: put the text in the shape's own `value`, or make the label a child of the shape it sits on.
13. Labels in English; content taken from the diagram-design source example; no animation (an `-animated` source is ported as its static final frame).
14. Structural styles come from `references/diagram-types.md` (ER tables, UML class boxes, lifelines, swimlanes) where the type has an entry.

## Budget line format

Each type reference lists its templates in a `## Templates` section, one line per template, in this exact form (the test parses it):

```markdown
- `templates/architecture.drawio` (vertex budget: 24): web, API, cache, and database in one trust zone.
```

The vertex budget counts every vertex cell in the file. It is not the same as the reader-facing complexity budget in the reference (for example "at most 9 nodes"), which excludes containers and labels.

## Type reference format

`references/types/<type>.md` uses these sections, in this order: `# <Type name>`, `## Best for`, `## Layout conventions` (draw.io styles, not SVG markup), `## Budget`, `## Anti-patterns` (2 to 4 items), `## Templates`, then the attribution line `Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).`

Ported from diagram-design (MIT, github.com/cathrynlavery/diagram-design); see `NOTICE.md`.
