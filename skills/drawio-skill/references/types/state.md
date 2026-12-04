# State machine

## Best for

Finite state logic where the trigger of each transition is the point: order status, auth state, connection lifecycle, form wizard, job queue status. The lifecycle phase map variant fits one subject moving through 4 to 5 primary phases, with waits, retries, cancellation, and terminal outcomes as important as the happy path.

Prefer Sequence when time-ordered messages between actors carry the story. Use the plain state machine when dense events and guards dominate, and the lifecycle phase map when one subject's progress does.

## Layout conventions

- States are `rounded=1;arcSize=8;whiteSpace=wrap;fillColor=#ffffff;strokeColor=#333333;` with a bold name and a one-line sublabel in the value.
- Start is a 20x20 `ellipse;aspect=fixed;fillColor=#333333;`; end is `ellipse;shape=endState;fillColor=#333333;`.
- Transitions are orthogonal edges labelled `EVENT [guard] / action` (omit parts you do not need), each with `labelBackgroundColor=#ffffff`. A back transition (reject, revise) is dashed and routed above the row with waypoints.
- Orient along the dominant flow (left to right or top to bottom); rearrange before crossing transitions.
- One focal state in `accent` (`#ffe6cc`/`#d79b00`), usually the happy completion or the error state; its incoming transition may share the accent stroke.
- Lifecycle phase map: three `swimlane;horizontal=0;startSize=40;` bands (PRIMARY PHASES, WAIT / RECOVERY, TERMINAL OUTCOMES) with states as children. Waits and retries use `warning`, failure `danger`, cancellation `neutral`, completion `success`; a small uppercase tag (WAIT, RECOVERY, TERMINAL) names the role so colour never carries it alone.

## Budget

At most 9 states and no more transitions than states x 2. Lifecycle phase map: 4 to 5 primary phases, at most 2 wait/recovery states, at most 2 terminal states, at most 10 transitions.

## Anti-patterns

- "From any state" transitions drawn from every state; write one annotation (`* -> Error on timeout`) instead.
- Unlabelled transitions: the trigger is the whole point.
- Interruption states placed on the primary rail, or cancellation and failure collapsed into one colour-only state.
- Actor messages disguised as phases; that is a Sequence diagram.

## Templates

- `templates/state.drawio` (vertex budget: 10): content publishing machine (Draft, In Review, Published, Archived) with Published focal, a dashed reject loop, and start and end markers.
- `templates/state-lifecycle.drawio` (vertex budget: 20): newsletter lifecycle phase map with five primary phases, an approval wait and a delivery retry, and Cancelled and Failed terminal outcomes.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
