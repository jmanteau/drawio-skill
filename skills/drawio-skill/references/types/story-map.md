# Story map

## Best for

A user story map: the whole story in narrative order left to right, priority top to bottom, and where the first release is cut. The release cut is the point of the diagram. Use Kanban for work state and User journey for one persona's feelings.

## Layout conventions

- Backbone: up to 5 activity cards (200px on a 220px pitch, `rounded=1;fillColor=#f5f5f5;strokeColor=#666666;`) with the bold activity name over an `ACTIVITY n` eyebrow.
- Walking skeleton: one or two step cards (30px, `fillColor=#ffffff;strokeColor=#333333;`) stacked under each activity; reserve room for two so rows align.
- Release slices: full-width band containers (80px) alternating `fillColor=#f5f5f5` and none, no stroke. The slice label (`MVP`, `RELEASE 2`, `LATER`) and the story cards are children of the band, so nothing overlaps. Story cards carry the bold title over a 10px `#666666` ticket line (`RPT-114 · 3pt`).
- Dashed column separators (`dashed=1;opacity=40;`) in the gutters whenever a slice has a gap.
- Release cut: a free-standing `strokeColor=#d79b00;strokeWidth=2;` line directly under the MVP band, with a `RELEASE CUT` label at its right end.
- Riskiest story: `dashed=1;fillColor=#ffe6cc;strokeColor=#d79b00;` with a small rectangular `RISK` tag as its child.
- Legend strip: story card, highest risk, release cut.

## Budget

At most 5 activities, 3 release slices, 12 story cards, 4 cards per slice; two accent elements (the cut and the riskiest card).

## Anti-patterns

- No release cut: a backlog in a grid.
- Columns ordered by priority instead of narrative sequence.
- Slices named by date (`Q3`) instead of scope (`MVP`).
- State columns or a sentiment curve; those are Kanban and User journey.

## Templates

- `templates/story-map.drawio` (vertex budget: 40): reporting first release, four activities, MVP / Release 2 / Later slices, Row-level permissions as the riskiest story.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
