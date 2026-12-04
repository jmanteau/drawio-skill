# Git graph

## Best for

Branching models, release and hotfix flows, backports, and explaining a merge versus a rebase: the claim is what happened on which branch, with time reading left to right and a merge existing only as a commit with two parents.

Prefer Timeline when events sit on a calendar with no branch topology, Swimlane when ownership and handoffs are the claim, and Gantt when duration and overlap matter. For a quick text-first graph, Mermaid `gitGraph` is an alternative.

## Layout conventions

- One horizontal lane per branch, main or trunk on top, lanes 140px apart; branch names right-aligned in a monospace `text` cell left of the lanes.
- A shared column grid for time (110px pitch); the cue "time →" sits above the first column.
- Commits are 20x20 `ellipse;aspect=fixed;fillColor=#333333;`. Merge commits are 30x30 `ellipse;shape=doubleEllipse;fillColor=#ffffff;strokeWidth=2;` with the word "merge" as their value above the dot (`verticalLabelPosition=top`), so the label never sits on the incoming parent edge.
- Edges are parent-to-child links, `edgeStyle=orthogonalEdgeStyle;endArrow=none;strokeWidth=2;`: same-lane links exit right and enter left; a branch-off leaves the parent's bottom and enters the first branch commit's left; a merge enters the merge commit's bottom.
- Commit annotations (cut, hotfix) are the commit's own value below the dot. A tag is a small rounded outlined box above its commit, not a lane.
- At most 2 focal commits (typically the hotfix and the tagged release) in `fillColor=#ffe6cc;strokeColor=#d79b00;`. A bottom legend explains commit, merge ring, and focal colour.

## Budget

2 to 5 lanes, 4 to 16 commits, at most 2 focal commits. More than 16 commits needs an overview plus a zoom; more than 5 lanes is two diagrams.

## Anti-patterns

- A merge drawn as a line joining a lane with no merge commit.
- A merge with one or three parents, or a parent on a later column.
- Tags drawn as an extra lane.
- Colouring every branch differently with no meaning attached.

## Templates

- `templates/git-graph.drawio` (vertex budget: 30): main, release/1.2, and feat/billing with a feature merge, a release cut, a focal hotfix, the tagged v1.2.0 release, and the merge back to main.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
