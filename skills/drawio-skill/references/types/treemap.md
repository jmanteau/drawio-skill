# Treemap

## Best for

Part-of-whole where the relative sizes are the story: disk and bundle usage, spend breakdowns, market share, population, time allocation. The marimekko variant is a two-way part-of-whole: column width is the category's share, segment height the series' share within it, so area is the joint share (CI minutes by pipeline and runner OS, spend by team and vendor).

Prefer Bar when exact ranked values matter more than proportion, Nested for containment without quantity, and Tree for a hierarchy you trace parent to child. A marimekko with equal column widths is a 100% stacked bar; with one series it is a bar chart.

Values are drawn, not data-bound; for live data use Mermaid or a charting tool.

## Layout conventions

- Squarified layout: sort descending and lay each row against the shorter side of the remaining space so cells stay near square. Never stripes.
- Tiles are touching rectangles on the 10px grid (shared edges, no gutters), `rounded=0;strokeColor=#666666;`. Grid snapping moves area: check each cell's relative error, worst on the smallest cell.
- Fill is a rank ramp of one grey, `fillColor=#666666;fillOpacity=40` down to `8`, stronger contrast for larger cells. One focal cell, chosen editorially: `fillColor=#ffe6cc;strokeColor=#d79b00;strokeWidth=2;`.
- Labels are the cell's own value, top-left (`align=left;verticalAlign=top;spacingLeft=12;`): bold name, then value and share on the next line. A sliver gets no text; name it and its share in the legend.
- Marimekko: columns separated by a constant 10px gutter, every column full height, segments touching inside a column with one series order top to bottom. The ramp runs per series, not per cell. Column captions under the plot print the name and share of the whole (`web · 31%`).
- Legend strip: a source line with unit, period, total, and rounding note, then keys for the focal cell, the ramp direction ("stronger contrast is larger"), and any unlabelled sliver.

## Budget

Treemap: 4 to 8 cells, one level of nesting at most, 1 focal cell. Marimekko: 3 to 8 columns, 2 to 5 series, 1 focal segment. Past the cap, group the tail into a named "Other".

## Anti-patterns

- Stripe layout, or a cell widened or padded to fit its label: the size is the data.
- One hue per cell or series instead of the grey ramp plus one accent.
- Dropping a small part, or a stated total the parts contradict beyond disclosed rounding.
- Marimekko with equal-width columns, gaps between segments, or a series drawn at zero height where it is absent.

## Templates

- `templates/treemap.drawio` (vertex budget: 20): world population by continent, mid-2023, Asia focal, Oceania as an unlabelled sliver named in the legend.
- `templates/marimekko.drawio` (vertex budget: 30): 30 days of CI minutes by pipeline (web, api, mobile, infra, docs) and runner OS, mobile on macOS focal.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
