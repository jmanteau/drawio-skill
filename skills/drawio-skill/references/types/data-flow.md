# Data flow

## Best for

A role-scoped data pipeline: which role acts at each step (ingest, store, transform, analyze, publish), what each step takes in and puts out, and where the critical handoff between roles is.

Prefer Swimlane for general business handoffs without data types, Medallion when storage tiers are the subject, and Steps when there is one actor.

## Layout conventions

- Numbered step pills across the top (`rounded=1;arcSize=50;`), one per column, 240px apart; the focal step in `accent`.
- One lane per role, as in the Cross-Functional Flowchart entry of `references/diagram-types.md`: a pool holding `swimlane;horizontal=0;` lanes with the uppercase role in the header band.
- A node only where a role is active in a step (no placeholder boxes): a white rounded card with the title, a monospace payload line, and the tool. Three child chips: the role code top left, the input data type bottom left, the output data type bottom right.
- Data type chips: Stream `success`, Dataset `primary`, Table `warning`, Dashboard `danger`.
- Orthogonal edges, horizontal first then one bend down into the next lane's top. Exactly one labelled edge, the focal cross-role handoff, in the accent stroke with `labelBackgroundColor=#ffffff`; the published output in the `primary` stroke.
- Legend rows for data types and flow styles, drawn with free-standing edges.

## Budget

At most 4 lanes and 6 steps, 2 data chips per node, 1 labelled arrow; focal is one node, one step, and one arrow.

## Anti-patterns

- Empty placeholder cells for roles that do not act in a step.
- More than one labelled arrow, or diagonal arrows.
- Accent on more than one node, step, or arrow; colouring arrows by the node they leave.

## Templates

- `templates/data-flow.drawio` (vertex budget: 50): five steps across Data Engineer, Data Scientist, and Analytics Analyst lanes, with Clean & Model focal.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
