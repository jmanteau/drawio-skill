# Procedure chart

## Best for

An administrative procedure where the paperwork matters as much as the people: who handles a form, what happens to it at each step, where it waits, who checks it, and where each copy ends up. Claims, requests, or approvals routed between offices, records workflows, before/after methods studies. The grammar follows the procedure chart in AFMAN 38-102 §11.3 and its Figure 11.4 symbols.

Prefer Flowchart for decision logic (here a diamond is an inspection, never a decision), Swimlane for ownership without paperwork, and Process or Sequence for payload handoffs between systems.

## Layout conventions

- Rows are steps, top to bottom, numbered in a left gutter; every symbol of one step shares the row's centre line (100px pitch).
- One personnel column on the left, then one column per office: tall `rounded=0;verticalAlign=top;align=left;` rectangles, alternating `#f5f5f5` and `#ffffff`, with symbols as children.
- Symbols are 30x30 with the comment and a smaller meta line (ID, time, role) as the shape's own value, placed to the right with `labelPosition=right;align=left;`. Personnel comments are present tense, paperwork comments past tense.
- Shapes per Figure 11.4: origination `rounded=0`, operation `ellipse`, move `shape=singleArrow;direction=south`, delay `shape=delay`, file `triangle;direction=south`, inspection `shape=mxgraph.flowchart.decision` (not `rhombus`: `validate.py` reads a rhombus as a flowchart decision and requires two exits, while an inspection has one), information take-off `triangle;direction=east`. The personnel track uses operation, inspection, and move only.
- Flow lines inside a column are `endArrow=none` edges, bottom to top. A column change leaves a move symbol as an orthogonal, arrowed handoff labelled `<ID> <from> → <to>` with `labelBackgroundColor=#ffffff`.
- One focal step in `accent`, usually the longest delay; its time sits in the same label.
- Artifact key below the rows (ID, title, copies, source, disposition), then a legend strip naming every symbol used.

## Budget

At most 12 steps, 1 personnel column plus at most 4 element columns, 3 artifacts, 24 activities, 6 handoffs, 2 accent elements. A longer procedure splits by phase.

## Anti-patterns

- A diamond used for a decision, or a legend listing "Decision" beside "Inspection".
- Personnel and paperwork symbols in the same column, or a second personnel column for a second person.
- A document jumping columns without a move symbol and a labelled handoff.
- Colour as the only difference between symbols; shapes must read in greyscale.

## Templates

- `templates/procedure-chart.drawio` (vertex budget: 50): expense claim reimbursement over eight steps across Requester, Approver, and Finance office, with the tray delay focal, two handoffs, an information take-off, an artifact key, and the Figure 11.4 legend.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
