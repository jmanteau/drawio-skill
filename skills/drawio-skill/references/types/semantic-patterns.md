# Semantic patterns

## Best for

Figures where behaviour, state, enforcement, or risk is load-bearing. A semantic pattern says what the system does; its nearest visual type supplies the layout grammar. Choose a pattern first when one matches, otherwise choose a visual type directly. Use one primary pattern per figure; a second may supply at most one supporting primitive. Every label and outcome must be readable in the static frame.

## Layout conventions

- **Fan-in queue / bottleneck** (many arrivals compete for finite capacity; nearest type Data flow, or Process when service stages dominate). Sources in a column, fan-in edges entering the queue's left side at `k/(N+1)`; the queue is a `swimlane` container whose header states capacity and depth (`5 slots`, `DEPTH 5/5`), with one child cell per slot shaded neutral, `warning`, then `danger`; one constrained service in `accent`; an admitted path and a dashed `danger` backpressure path. Units on every rate (`8 req/sec`).
- **Stage framework with semantic slots** (the same questions repeat across stages; nearest type Process, Swimlane only when rows are owners). A stage by slot grid of table cells with stable slot labels, explicit `—` or "Not applicable" cells, and one output per stage. Reuse `templates/process.drawio`.
- **Unstructured input to structured artifact** (a conversation becomes a durable record; nearest type Data flow). A short source excerpt, one named transformation, the artifact as a table shape with field and value rows, at most 3 provenance edges from statements to fields, and unknown fields shown. Reuse `templates/data-flow.drawio`.
- **Paired policy-evaluation traces** (two similar requests reach different outcomes; nearest type Flowchart). A rule column and two trace columns sharing the same rows; each status cell states `✓ PASS`, `× FAIL`, `— SKIPPED`, or `○ NOT REACHED` in text plus fill and dash; the denied trace stops at its failing rule; one `accent` FIRST DIVERGENCE marker pointing at the first differing cell; a status legend.
- **Secure paved road** (routes across trust boundaries, permitted and blocked; nearest type Architecture). Up to 3 dashed zone containers, the approved route in a thick `success` stroke with positive labels (`GIT PUSH`, `✓ PASS`), one privileged gate in `accent`, the forbidden route dashed `danger` ending in `endArrow=baseDash` at the boundary firewall, and dotted audit edges to an audit store.
- **Governance / control catalog** (controls grouped by enforcement surface; nearest type Layer stack, DP security matrix for role permissions). One band per surface, named controls with actor and timing text. Reuse `templates/layers.drawio`.
- **Compensating security layers** (each defence covers what the previous one missed; nearest type Layer stack, Nested for containment). Ordered layers with the mitigation and the escaped risk per layer, ending in a stated residual risk. Reuse `templates/layers.drawio`.
- **Traceable block decomposition** (citable sub-elements with stable ids; nearest type Tree). Each block shows a dotted id badge and a noun-phrase name; the full record lives in cell metadata, not visible text. Reuse `templates/tree-block-decomposition.drawio`.
- **Lifecycle phase map** (one subject through phases, waits, retries, terminal outcomes; nearest type State Machine). A primary phase rail, a separate interruption band, and a terminal band with distinct cancelled and failed states. Reuse `templates/state-lifecycle.drawio`.

## Budget

Apply the stricter of the pattern budget and the visual type budget, and stay under the nine-primary-node overview target.

- Fan-in queue: at most 5 sources, 5 slots, one bottleneck, two outcomes.
- Stage framework: 3 to 6 stages, 3 to 4 slot kinds, at most 20 populated cells.
- Structured artifact: at most 4 exchanges, 6 fields, 3 provenance links.
- Policy traces: exactly 2 traces, 3 to 6 rules, at most 12 status cells, one first divergence.
- Paved road: at most 3 trust zones, 8 components, 10 paths, 2 forbidden paths, one privileged gate.
- Control catalog: 3 to 5 surfaces, at most 24 controls. Security layers: 3 to 5 layers, one risk thread. Block decomposition: Tree's caps. Lifecycle: 4 to 5 phases, at most 9 states and 10 transitions.

## Anti-patterns

- Colour alone carrying status, overload, or trust: every state needs text, and blocked or skipped paths need a dash or stop symbol too.
- A forbidden path that crosses into the protected zone, or a bypass that visually rejoins the approved route.
- Continuing a denied trace as if downstream rules ran, or treating SKIPPED and NOT REACHED as synonyms.
- An equal-width pipeline that hides contention, or capacity implied only by box size.

## Templates

- `templates/paved-road.drawio` (vertex budget: 20): developer push through CI and a privileged gate into an isolated runtime, with an attacker's bypass stopped at the boundary firewall and audit logging to a SOC.
- `templates/policy-trace.drawio` (vertex budget: 30): five ordered rules evaluated for a read-only and a sensitive-write request, diverging at the data-class rule.
- `templates/queue.drawio` (vertex budget: 20): four ingress sources filling a 5-slot FIFO in front of an 8 req/sec worker, with 429 backpressure to an overflow sink.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
