# Schedule network

## Best for

Showing which precedence chain determines project completion, and where the slack is: a critical-path (activity-on-node) network with early and late start and finish per task.

Prefer Timeline or a Gantt chart when the reader needs dates on a time axis; a schedule network has no time scale.

## Layout conventions

- One node per task, a rounded box (`rounded=1;arcSize=3;align=left;verticalAlign=top;fontFamily=Courier New;`, 240x180) whose value lists the task name in bold, the duration, ES/EF, LS/LF, total float (TF), and CRITICAL or FLOAT.
- Columns by precedence rank, left to right; parallel tasks of one rank stack vertically.
- Finish-to-start links are `edgeStyle=orthogonalEdgeStyle;rounded=1;endArrow=open;`, from the predecessor's right side to the successor's left side, ends spread at 1/3 and 2/3 when two links share a side.
- Critical tasks and links use `strokeColor=#333333;strokeWidth=2;`; tasks with float and their links use `strokeColor=#666666;strokeWidth=1;`. The CRITICAL/FLOAT word repeats the encoding so colour is not the only signal.
- The project finish as a heading, and a footer naming the unit, origin, link type, and that widths are not proportional to time.
- Compute the numbers: ES is the maximum predecessor EF (0 at a start), EF = ES + duration, the finish is the maximum terminal EF, and TF = LS - ES.

## Budget

A connected DAG of 2 to 8 tasks, at most 12 links and 5 precedence ranks; task names at most 18 characters.

## Anti-patterns

- A pseudo-time axis or task widths proportional to duration.
- Numbers that do not follow from the durations and links.
- Accenting the critical path with colour alone.

## Templates

- `templates/schedule-network.drawio` (vertex budget: 10): five tasks (Scope, Build, Prepare, Integrate, Release) with a 9-day finish, Prepare carrying one day of float.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
