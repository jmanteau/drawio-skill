# Diagram Type Presets

When the user requests a specific diagram type, apply the matching preset below for shapes, styles, and layout conventions. These presets set **structural** style keywords (e.g. ERD's `shape=table;childLayout=tableLayout`); a user style preset (see `references/style-presets.md`) layers color/font/edge/extras on top.

Read this file when:
- The user names one of these diagram types (ERD, UML class, sequence, C4, architecture, ML/DL model, flowchart, SysML, BPMN, network topology, cross-functional/swimlane)
- You're choosing shape vocabulary or layout direction for a new diagram
- No type is named, or the requested type may not fit the content: use the selection guide

## Selection guide

Pick the type from what the reader must see, then start from its template. When no type is named, choose from this table; when the requested type fights the content (a "flowchart" of an order moving from placed to refunded is a lifecycle), name the better type in the plan line (`references/design-rules.md`). Load the type's reference before drawing. Templates follow `templates/README.md`; Route says how to produce the final diagram.

Routes: **XML** = copy the template and edit the XML; **Mermaid** = `references/mermaid-authoring.md` (draw.io 30 or later, no custom styling); **Generator** = a bundled script builds the geometry.

### Structure and systems

| If you're showing… | Type | Template | Route |
| --- | --- | --- | --- |
| Components and connections in one snapshot; nested admin vs traffic scopes | Architecture (§ Architecture Diagram below) | `templates/architecture.drawio`, `templates/architecture-containment.drawio` | XML; `diagramctl.py build` when a source exists |
| Structural change between before and after topologies, with a changes ledger | Architecture delta (`references/types/architecture-delta.md`) | `templates/architecture-delta.drawio` | XML |
| Legacy IT landscape by phase or department (the before state) | IT current-state (`references/types/it-state.md`) | `templates/it-state.drawio` | XML |
| End-to-end data stack on a container cluster | High-level (`references/types/high-level.md`) | `templates/high-level.drawio`, `templates/high-level-vertical.drawio`, `templates/datalake.drawio` | XML |
| Where software runs: zones, hosts, artifacts, replicas, ports | Deployment (`references/types/deployment.md`) | `templates/deployment.drawio` | XML; `diagramctl.py views --views deployment` for a model |
| What depends on what, with fan-in and cycles a tree cannot express | Dependency graph (`references/types/dependency.md`) | `templates/dependency.drawio`, `templates/arc-diagram.drawio` | XML; `autolayout.py` above about 15 nodes |
| Integration topology of a data platform: sources, core, consumers | DP integration (`references/types/dp-integration.md`) | `templates/dp-integration.drawio` | XML |
| Per-role or per-component access permissions | DP security matrix (`references/types/dp-security-matrix.md`) | `templates/dp-security-matrix.drawio` | XML |
| Multi-tier data storage with quality levels and access policies | Medallion (`references/types/medallion.md`) | `templates/medallion.drawio` | XML |
| Hierarchy through containment or scope | Nested (`references/types/nested.md`) | `templates/nested.drawio` | XML |
| Stacked abstraction levels | Layer stack (`references/types/layers.md`) | `templates/layers.drawio` | XML |
| Parent to children relationships | Tree (`references/types/tree.md`) | `templates/tree.drawio`, `templates/tree-block-decomposition.drawio` | XML; Mermaid `mindmap` for a quick sketch |
| Human, agent, or team ownership, reporting, escalation | Org chart (`references/types/org-chart.md`) | `templates/org-chart.drawio` | XML |
| Network devices, subnets, and links | Network topology (§ Network Topology below) | none; start from the styles below | XML |
| System context, containers, components with drill-down | C4 (§ C4 Model below) | none; write `c4.py` input JSON | Generator `c4.py` |
| Neural network layers and tensor shapes | ML / deep learning (§ ML / Deep Learning below) | none; start from the styles below | XML |
| Systems engineering blocks, ports, requirements | SysML (§ SysML below) | none; start from the styles below | XML |

### Process and behaviour

| If you're showing… | Type | Template | Route |
| --- | --- | --- | --- |
| Decision logic with branches | Flowchart (§ Flowchart below) | `templates/flowchart.drawio` | XML; Mermaid `flowchart` with no styling |
| Time-ordered messages between actors | Sequence (§ Sequence Diagram below) | `templates/sequence.json` → `templates/sequence.drawio`, `templates/sequence-oauth.json` → `templates/sequence-oauth.drawio` | Generator `seqlayout.py` |
| States, transitions, and guards | State machine (`references/types/state.md`) | `templates/state.drawio`, `templates/state-lifecycle.drawio` | XML; Mermaid `stateDiagram-v2` |
| Cross-functional process with handoffs | Swimlane (§ Cross-Functional Flowchart below) | `templates/swimlane.drawio` | XML |
| Business process with BPMN events and gateways | BPMN (§ BPMN below) | none; start from the styles below | XML |
| Multi-actor sequential process with data handoffs | Process (`references/types/process.md`) | `templates/process.drawio` | XML |
| A short ordered method with numbered stages | Steps (`references/types/steps.md`) | `templates/steps.drawio` | XML |
| Reinforcing cycle where the last step feeds the first | Loop (`references/types/loop.md`) | `templates/loop.drawio` | XML |
| People and paperwork through an administrative procedure | Procedure chart (`references/types/procedure-chart.md`) | `templates/procedure-chart.drawio` | XML |
| What a person does across stages of an experience, and how it feels | User journey (`references/types/journey.md`) | `templates/journey.drawio` | XML; Mermaid `journey` |
| Customer actions vs hidden service work, with a line of visibility | Service blueprint (`references/types/service-blueprint.md`) | `templates/service-blueprint.drawio` | XML |
| Narrative backbone sliced into releases, with the cut line | Story map (`references/types/story-map.md`) | `templates/story-map.drawio` | XML |
| Commands, events, and read models across ordered stages | Event modeling (`references/types/event-modeling.md`) | `templates/event-modeling.drawio` | XML |
| Work in progress by state, with WIP limits and blocked items | Kanban (`references/types/kanban.md`) | `templates/kanban.drawio` | XML; Mermaid `kanban` |
| Causes of one observed effect, grouped by category | Fishbone (`references/types/fishbone.md`) | `templates/fishbone.drawio` | XML |
| A biological process as a species and process graph | SBGN (`references/types/sbgn.md`) | `templates/sbgn.drawio` | XML |
| Branching models, release and hotfix flows | Git graph (`references/types/git-graph.md`) | `templates/git-graph.drawio` | XML; Mermaid `gitGraph` |

### Data and schemas

| If you're showing… | Type | Template | Route |
| --- | --- | --- | --- |
| Entities, fields, and relationships | ERD (§ ERD below) | `templates/er.drawio` | Generator `sqlerd.py` from DDL; XML otherwise |
| Physical tables: SQL types, constraints, indexes, column-level FKs | Database schema (`references/types/db-schema.md`) | `templates/db-schema.drawio` | Generator `sqlerd.py` from DDL; XML otherwise |
| Classes with operations, inheritance, composition | UML class (§ UML Class Diagram below) | `templates/uml-class.drawio` | XML |
| Role-scoped data flow: who does what at each pipeline step | Data flow (`references/types/data-flow.md`) | `templates/data-flow.drawio` | XML |
| Source requirements, design, and tests linked by IDs, gaps explicit | Requirement traceability (`references/types/requirement-traceability.md`) | `templates/requirement-traceability.drawio` | XML |
| Fixed-width packet fields by bit offset and length | Packet structure (`references/types/packet-structure.md`) | `templates/packet-structure.drawio` | XML |

### Time and planning

| If you're showing… | Type | Template | Route |
| --- | --- | --- | --- |
| Events positioned in time | Timeline (`references/types/timeline.md`) | `templates/timeline.drawio` | XML; Mermaid `timeline` |
| Tasks and phases on a timeline | Gantt (`references/types/gantt.md`) | `templates/gantt.drawio` | XML; Mermaid `gantt` |
| Task precedence, critical path, and float | Schedule network (`references/types/schedule-network.md`) | `templates/schedule-network.drawio` | XML |
| Value chain against evolution | Wardley map (`references/types/wardley.md`) | `templates/wardley.drawio` | XML; Mermaid `wardley` |

### Positioning and sets

| If you're showing… | Type | Template | Route |
| --- | --- | --- | --- |
| Two-axis positioning or prioritisation (impact vs effort) | Quadrant (`references/types/quadrant.md`) | `templates/quadrant.drawio`, `templates/quadrant-consultant.drawio` | XML; Mermaid `quadrantChart` |
| Overlap between sets | Venn (`references/types/venn.md`) | `templates/venn.drawio` | XML |
| Ranked hierarchy or conversion drop-off | Pyramid / funnel (`references/types/pyramid.md`) | `templates/pyramid.drawio` | XML |

### Charts (static values)

Chart templates draw their values as shapes; nothing is data-bound. For live data use Mermaid `xychart`, `sankey`, or `radar`, or a charting tool.

| If you're showing… | Type | Template | Route |
| --- | --- | --- | --- |
| Quantitative comparison across categories; two values per category (dumbbell) | Bar chart (`references/types/bar.md`) | `templates/bar.drawio`, `templates/dumbbell.drawio` | XML; Mermaid `xychart` for data |
| A start total bridged to an end total by signed contributions | Waterfall (`references/types/waterfall.md`) | `templates/waterfall.drawio` | XML |
| Trends over time; two-state change (slopegraph); distributions (ridgeline); stacked flow (streamgraph); rank movement (bump) | Line chart (`references/types/line.md`) | `templates/line.drawio`, `templates/slopegraph.drawio`, `templates/ridgeline.drawio`, `templates/streamgraph.drawio`, `templates/bump.drawio` | XML; Mermaid `xychart` for data |
| Correlation of two variables; bubble, beeswarm, and box-plot variants | Scatter plot (`references/types/scatter.md`) | `templates/scatter.drawio`, `templates/bubble.drawio`, `templates/beeswarm.drawio`, `templates/box-plot.drawio` | XML |
| Cross-tabulated data; fill encodes value per cell | Heatmap (`references/types/heatmap.md`) | `templates/heatmap.drawio` | XML |
| Part of whole where relative sizes are the story | Treemap (`references/types/treemap.md`) | `templates/treemap.drawio`, `templates/marimekko.drawio` | XML |
| One bounded whole counted in equal units out of 100 | Unit grid (`references/types/unit-grid.md`) | `templates/unit-grid.drawio` | XML |
| A quantity splitting and merging across stages | Sankey (`references/types/sankey.md`) | `templates/sankey.drawio` | XML; Mermaid `sankey` for data |
| Several entities scored across 3 to 5 criteria | Radar / spider (`references/types/radar.md`) | `templates/radar.drawio` | XML; Mermaid `radar` for data |
| One series across cyclic categories | Polar chart (`references/types/polar.md`) | `templates/polar.drawio` | XML |

### Isometric (lower fidelity)

draw.io's isometric shapes (`shape=isoCube2`, `shape=isoRectangle`) approximate the axonometric examples; expect manual polish.

| If you're showing… | Type | Template | Route |
| --- | --- | --- | --- |
| Parts of one object pulled apart along one axis | Exploded axonometric (`references/types/exploded.md`) | `templates/exploded.drawio`, `templates/exploded-ai-stack.drawio`, `templates/exploded-keyboard.drawio`, `templates/exploded-phone.drawio`, `templates/exploded-unboxing.drawio` | XML |
| One floor or site seen from above at an angle | Axonometric plan (`references/types/axonometric-plan.md`) | `templates/axonometric-plan.drawio`, `templates/axonometric-plan-campus.drawio`, `templates/axonometric-plan-coffee-shop.drawio`, `templates/axonometric-plan-warehouse.drawio` | XML |

### Semantic patterns

When behaviour, enforcement, or risk carries the meaning, pick the pattern first, then use the nearest type's layout. Patterns are described in `references/types/semantic-patterns.md`.

| If you're showing… | Pattern → nearest type | Template | Route |
| --- | --- | --- | --- |
| Trust boundaries plus permitted and forbidden ingress or deploy paths | Secure paved road → Architecture | `templates/paved-road.drawio` | XML |
| Two rule traces with pass, fail, skipped, not reached, and first divergence | Paired policy-evaluation traces → Flowchart | `templates/policy-trace.drawio` | XML |
| Fan-in, queue depth, finite capacity, bottleneck | Fan-in queue → Data flow | `templates/queue.drawio` | XML |
| One subject through phases, waits, retries, cancellation, terminal outcomes | Lifecycle phase map → State machine | `templates/state-lifecycle.drawio` | XML |
| ID-addressable decomposition with per-block I/O and a code link | Traceable block decomposition → Tree | `templates/tree-block-decomposition.drawio` | XML |
| Controls grouped by where they are enforced | Governance / control catalog → Layer stack | `templates/layers.drawio` | XML |
| Defences that compensate for prior gaps, with residual risk | Compensating security layers → Layer stack | `templates/layers.drawio` | XML |
| Repeated question, input, governance, output slots across stages | Stage framework with semantic slots → Process | `templates/process.drawio` | XML |
| Conversation or loose input becomes a structured durable artifact | Unstructured input → structured artifact → Data flow | `templates/data-flow.drawio` | XML |

### Don't draw

| If you're showing… | Use instead |
| --- | --- |
| A list of things | A table or bullets |
| An attribute-only before and after | A table; topology changes are an Architecture delta |
| A one-shape "diagram" | A sentence |
| Something a 3-column table says as well | The table |

Rules of thumb: if two types seem useful, pick the dominant axis; if the content is past the type's budget, split into an overview page and detail pages.

## ERD (Entity-Relationship Diagram)

**From SQL DDL, don't hand-build**: `python3 scripts/sqlerd.py schema.sql -o graph.json` parses `CREATE TABLE` into per-table nodes (PK/FK-marked column lists) + crow's-foot FK edges for autolayout. Hand-build with the styles below when there's no DDL to parse.

| Element | Style | Notes |
|---------|-------|-------|
| Table | `shape=table;startSize=30;container=1;collapsible=1;childLayout=tableLayout;fixedRows=1;rowLines=0;fontStyle=1;strokeColor=#6c8ebf;fillColor=#dae8fc;` | Each table is a container |
| Row (column) | `shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;fontSize=12;` | Child of table, `parent=tableId` |
| PK column | Bold text: `fontStyle=1` on the row | Mark with `PK` prefix or key icon |
| FK relationship | Dashed edge: `dashed=1;endArrow=ERmandOne;startArrow=ERmandOne;` | Use ER notation arrows |
| Layout | TB, tables spaced 300px apart | Group related tables vertically |

**Best for:** Conceptual and logical data models, API resource relationships, and domain models, where the story is entities and cardinality. For the physical schema with SQL types and column-to-column keys, generate from DDL with `sqlerd.py`.

**Budget:** At most 8 entities per page; split larger models by cluster.

**Anti-patterns:**

- An edge for every foreign key on a model with dozens of tables: lay out by cluster instead.
- Different cardinality notations at the two ends of one relationship.
- Padding tables to equal height: natural height by row count is fine.

**Templates:**

- `templates/er.drawio` (vertex budget: 30): authors write articles; articles and tags are joined through ArticleTag; crow's-foot foreign keys run row to row.

## UML Class Diagram

| Element | Style | Notes |
|---------|-------|-------|
| Class box | `swimlane;fontStyle=1;align=center;startSize=26;html=1;` | 3-section: title / attributes / methods |
| Separator | `line;strokeWidth=1;fillColor=none;align=left;verticalAlign=middle;spacingTop=-1;spacingLeft=3;spacingRight=10;rotatable=0;labelPosition=left;points=[];portConstraint=eastwest;` | Between sections |
| Inheritance | `endArrow=block;endFill=0;` | Hollow triangle arrow |
| Implementation | `endArrow=block;endFill=0;dashed=1;` | Dashed + hollow triangle |
| Composition | `endArrow=diamondThin;endFill=1;` | Filled diamond |
| Aggregation | `endArrow=diamondThin;endFill=0;` | Hollow diamond |
| Layout | TB, classes 250px apart | Interfaces above implementations |

**Best for:** The static structure of an object model: classes, what they own, what they inherit, and what they depend on. The operations compartment and the typed arrowheads are what ER cannot express.

**Budget:** At most 7 classes (4 to 5 is the normal size), 8 relationships, 5 members per compartment (overflow becomes a `…` row), and 2 accent elements; split by package beyond that.

**Anti-patterns:**

- Getters and setters listed as operations: show behaviour that matters.
- Composition and aggregation used interchangeably: the filled diamond means the part dies with the whole.
- Associations without multiplicity.
- A class diagram with no inheritance and no operations: that is an ERD.

**Templates:**

- `templates/uml-class.drawio` (vertex budget: 20): a PaymentMethod interface realised by Card and BankTransfer and used by PaymentService; Order owns OrderLines and is aggregated by Customer.

## Sequence Diagram

**Don't hand-place sequence geometry** — `python3 scripts/seqlayout.py seq.json -o out.drawio` computes all lifeline/activation-bar/arrow coordinates deterministically from a participants + messages JSON (schema in the script docstring), using exactly the styles below. Hand-edit the output only for fragments (alt/loop frames), which are out of its scope.

| Element | Style | Notes |
|---------|-------|-------|
| Actor/Object | `shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;html=1;container=1;collapsible=0;recursiveResize=0;outlineConnect=0;portConstraint=eastwest;` | Lifeline with dashed vertical line |
| Sync message | `html=1;verticalAlign=bottom;endArrow=block;` | Solid line, filled arrowhead |
| Async message | `html=1;verticalAlign=bottom;endArrow=open;dashed=1;` | Dashed line, open arrowhead |
| Return message | `html=1;verticalAlign=bottom;endArrow=open;dashed=1;strokeColor=#999999;` | Grey dashed |
| Activation box | `shape=umlFrame;whiteSpace=wrap;` on the lifeline | Narrow rectangle on lifeline |
| Layout | LR, lifelines spaced 200px apart | Time flows top to bottom |

**Best for:** Request/response flows, protocol exchanges, multi-actor interactions over time, API call traces, incident reconstructions, and auth or token-refresh paths with branching.

**Budget:** At most 5 lifelines, 12 messages, one combined fragment (two only if each is a single-region `opt` or `loop`), 2 `alt` regions, no nested fragments, and one accent message (two at most).

**Anti-patterns:**

- Free-floating if/else arrow clusters instead of an `alt` or `opt` frame.
- Accent on both branches of an `alt`: it marks the one headline success message.
- UML operators beyond `alt`, `opt`, and `loop` (`par`, `break`, `ref`) in a reader-facing figure.

**Templates:**

- `templates/sequence.drawio` (vertex budget: 10): generated from `templates/sequence.json`; a page request through the Cloudflare edge cache to the Astro origin, then an async analytics beacon.
- `templates/sequence-oauth.drawio` (vertex budget: 10): generated from `templates/sequence-oauth.json`; a bearer-token call, a 401 branch (alt/else drawn as notes), a token refresh, a retry, and an async audit.

## C4 Model (System Context / Container / Component)

**Don't hand-build** — `python3 scripts/c4.py c4.json -o out.drawio` generates the whole multi-page set (one page per level, drill-down links from parent elements to child pages, Graphviz placement; schema in the script docstring). The styles below are what it emits — for hand-tweaks afterwards:

| Element | Style | Notes |
|---------|-------|-------|
| Person | `shape=mxgraph.c4.person2;html=1;whiteSpace=wrap;fontColor=#ffffff;fillColor=#083F75;strokeColor=#06315C;` | Dark-blue person shape, 200×180 |
| Software System | `rounded=1;arcSize=10;html=1;whiteSpace=wrap;fontColor=#ffffff;fillColor=#1061B0;strokeColor=#0D5091;` | 240×120 |
| External System | same, `fillColor=#8C8496;strokeColor=#736782;` | Grey = outside your control |
| Container | same, `fillColor=#23A2D9;strokeColor=#0E7DAD;` | Mid-blue |
| Component | same, `fillColor=#63BEF2;strokeColor=#2086C9;` | Light-blue |
| Database | `shape=cylinder3;size=15;boundedLbl=1;` + Container colors | Cylinder |
| Relationship | `endArrow=blockThin;endFill=1;html=1;fontSize=11;fontColor=#404040;strokeColor=#828282;labelBackgroundColor=#ffffff;` | Grey thin arrow, label = protocol/action |
| Label format | `Name` ⏎ `[Type: Tech]` ⏎ `description` | The standard three-line C4 label |
| Drill-down | wrap the element in `<UserObject link="data:page/id,<pageId>">` | Click jumps to the child page in draw.io / viewer |
| Layout | TB, one `<diagram>` page per level | Export a single page with `--page-index <n>` (1-based) |

**Best for:** Software architecture at a stated zoom level: who uses the system and what it talks to (context), its deployable parts (container), or one container's internals (component), with drill-down between pages.

**Budget:** At most about 9 elements and 12 relationships per page, one level of abstraction per page; split a busy level into several pages rather than shrinking it.

**Anti-patterns:**

- Mixing levels on one page (a component next to an external system).
- Relationships without a verb or technology label.
- Re-colouring elements away from the C4 roles: grey must keep meaning external.

**Templates:**

- No template: write `c4.py` input JSON (schema in the script docstring).

## Architecture Diagram

| Element | Style | Notes |
|---------|-------|-------|
| Layer/tier | `swimlane;startSize=30;` | Containers for grouping: Client / API / Service / Data |
| Service | `rounded=1;whiteSpace=wrap;html=1;` + tier color | Use color palette by tier |
| Database | `shape=cylinder3;whiteSpace=wrap;html=1;` | Green palette |
| Queue/Bus | `rounded=1;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;` | Yellow — place centrally for hub pattern |
| Gateway/LB | `shape=mxgraph.aws4.resourceIcon;` or `rounded=1;` with orange | Orange palette |
| External | `rounded=1;dashed=1;fillColor=#f5f5f5;strokeColor=#666666;` | Dashed border for external systems |
| Layout | TB or LR by tier count; ≥4 tiers → TB | Hub nodes centered |

**Best for:** System overviews, data-flow diagrams, integration maps, and infra topology; the containment variant when the network hierarchy itself (subscription, VNet, subnet) carries the meaning.

**Budget:** At most 9 nodes, 12 edges, 3 flat zones, and 2 accent elements. Containment: at most 2 administrative bands, 4 traffic scopes, and 8 nodes; split per subscription beyond that.

**Anti-patterns:**

- Every box in the accent colour: the hierarchy collapses.
- A bidirectional arrow where one direction is obvious from context.
- A managed PaaS service drawn inside a subnet: only its private endpoint belongs there.
- Colour as the only difference between an administrative band and a traffic box: the shapes (dashed band, rounded box) must differ.

**Templates:**

- `templates/architecture.drawio` (vertex budget: 30): a reader, Cloudflare edge, and focal Astro origin reading from an MDX bundle and a content CMS in one content zone, with a legend.
- `templates/architecture-containment.drawio` (vertex budget: 30): subscription and resource-group bands holding managed SQL and Key Vault, peered hub and spoke VNets with subnets, a focal checkout API, and private endpoints.

## ML / Deep Learning Model Diagram

For neural network architecture diagrams — ideal for papers targeting NeurIPS, ICML, ICLR.

| Element | Style | Notes |
|---------|-------|-------|
| Layer block | `rounded=1;whiteSpace=wrap;html=1;` + type color | Main building block |
| Input/Output | `fillColor=#d5e8d4;strokeColor=#82b366;` | Green |
| Conv / Pooling | `fillColor=#dae8fc;strokeColor=#6c8ebf;` | Blue |
| Attention / Transformer | `fillColor=#e1d5e7;strokeColor=#9673a6;` | Purple |
| RNN / LSTM / GRU | `fillColor=#fff2cc;strokeColor=#d6b656;` | Yellow |
| FC / Linear | `fillColor=#ffe6cc;strokeColor=#d79b00;` | Orange |
| Loss / Activation | `fillColor=#f8cecc;strokeColor=#b85450;` | Red/Pink |
| Skip connection | `dashed=1;endArrow=block;curved=1;` | Dashed curved arrow |
| Tensor shape label | Add shape annotation as secondary label: `value="Conv2D&#xa;(B, 64, 32, 32)"` | Use `&#xa;` for multi-line |
| Layout | TB (data flows top→bottom), layers 150px apart | Group encoder/decoder as swimlanes |

**Tensor shape convention:** annotate each layer with input/output tensor dimensions in `(B, C, H, W)` or `(B, T, D)` format. Place dimensions as the second line of the label using `&#xa;`.

**Best for:** Neural network architectures for papers and talks: the layer sequence, tensor shapes between layers, skip connections, and encoder/decoder grouping.

**Budget:** At most about 12 layer blocks per figure; collapse repeated blocks into one block with a `×N` label, and give every block its tensor shape.

**Anti-patterns:**

- Drawing every repeated layer of a deep stack instead of one block with `×N`.
- Missing or inconsistent tensor-shape notation between layers.
- Colours that do not follow the layer-type table, so the legend must be read to tell conv from attention.

**Templates:**

- No template yet: start from the styles above.

## SysML (Block Definition / Internal Block / Requirement / Parametric)

draw.io ships a native SysML 1.x shape library (`mxgraph.sysml.*`, ~60 shapes) — run `python3 scripts/shapesearch.py "sysml <keyword>"` for any element not listed below. Stereotype labels use guillemets as the first label line: `&#171;block&#187;` (HTML entities for « »). SysML behavioral diagrams (activity, state machine, use case, sequence) reuse the UML presets above; search `shapesearch.py "sysml activity"` / `"sysml state"` for the SysML-specific variants.

### Block Definition Diagram (bdd)

| Element | Style | Notes |
|---------|-------|-------|
| Block | `swimlane;fontStyle=1;align=center;startSize=40;html=1;` | Label `&#171;block&#187;&#xa;Name`; compartments (values / parts / operations) like UML class |
| Compartment separator | same `line;...` style as UML Class | Between compartments |
| Composite association | `html=1;endArrow=none;startArrow=diamondThin;startFill=1;` | Filled diamond at the whole (owner) end |
| Reference association | `html=1;endArrow=none;startArrow=diamondThin;startFill=0;` | Hollow diamond |
| Generalization | `edgeStyle=none;html=1;endArrow=block;endFill=0;endSize=12;` | Hollow triangle pointing at the parent block |
| Multiplicity | edge labels `1`, `0..1`, `1..*` near the ends | Offset with edge label geometry |
| Layout | TB, whole block on top, part blocks below, 250px apart | Same convention as UML class |

### Internal Block Diagram (ibd)

| Element | Style | Notes |
|---------|-------|-------|
| Frame | `rounded=0;html=1;verticalAlign=top;align=left;spacingLeft=10;fontStyle=1;container=1;` | Label `ibd [block] Name`; parts are children |
| Part | `rounded=0;whiteSpace=wrap;html=1;` | Label `partName : BlockType` |
| Port | `html=1;shape=mxgraph.sysml.port;sysMLPortType=flowN;` 20×20 | Child of the part, relative geometry pinned to its border |
| Connector | `html=1;endArrow=none;` | Solid line port-to-port |
| Item flow direction | `shape=triangle;fillColor=strokeColor;` 10×10 on the connector + item label | Triangle points along the flow |

### Requirement Diagram (req)

| Element | Style | Notes |
|---------|-------|-------|
| Requirement | `swimlane;fontStyle=1;align=center;startSize=26;html=1;` | Title `&#171;requirement&#187;&#xa;Name`; body compartment `id="R1.1"&#xa;text="..."` |
| Containment | `edgeStyle=none;html=1;startArrow=sysMLPackCont;startSize=12;endArrow=none;` | Crosshair-circle at the parent end |
| deriveReqt / satisfy / verify / refine | `html=1;endArrow=open;endSize=12;dashed=1;` + edge label `&#171;satisfy&#187;` | Dashed open arrow pointing at the requirement |
| Trace | same dashed style, label `&#171;trace&#187;` | |
| Layout | TB, parent requirements above children, 200px apart | Satisfy/verify sources (blocks, test cases) at the bottom |

### Parametric Diagram (par)

| Element | Style | Notes |
|---------|-------|-------|
| Constraint block | `rounded=1;whiteSpace=wrap;html=1;` | Label `&#171;constraint&#187;&#xa;{F = m · a}` |
| Parameter port | `rounded=0;html=1;fontSize=10;` 20×20 on the border | Label = parameter name (`m`, `a`, `F`) |
| Binding connector | `html=1;endArrow=none;` | Solid, no arrows |
| Value property | `rounded=0;whiteSpace=wrap;html=1;` | Label `name : Type` |
| Layout | LR, value properties on the outside, constraints centered | |

**Best for:** Model-based systems engineering views: system decomposition (bdd), part wiring through ports (ibd), requirement traceability (req), and engineering equations bound to values (par).

**Budget:** At most about 9 blocks or requirements per diagram and one diagram kind per page; keep the diagram frame label (`bdd [package] Name`) on every page.

**Anti-patterns:**

- Mixing bdd and ibd notation on one page (associations next to port connectors).
- Stereotypes written as plain text instead of guillemets.
- Satisfy and verify links without the stereotype label.

**Templates:**

- No template yet: start from the styles above.

## BPMN (Business Process)

draw.io ships ~200 native BPMN 2.0 shapes (`mxgraph.bpmn.*`). The official styles carry a long `points=[...]` connection-point list — run `python3 scripts/shapesearch.py "bpmn <element>"` for the full string; the styles below omit it for brevity and still render correctly.

| Element | Style | Notes |
|---------|-------|-------|
| Pool | `swimlane;html=1;childLayout=stackLayout;horizontal=1;startSize=30;horizontalStack=0;resizeParent=1;resizeParentMax=0;collapsible=0;` | Container; label rotated in the left header band |
| Lane | `swimlane;html=1;startSize=30;horizontal=0;collapsible=0;fillColor=none;` | Child of the pool, `parent=poolId`, one per role |
| Task | `shape=mxgraph.bpmn.task2;whiteSpace=wrap;rectStyle=rounded;size=10;html=1;container=1;expand=0;collapsible=0;taskMarker=abstract;` | `taskMarker=user\|service\|script\|manual\|send\|receive\|businessRule` for typed tasks |
| Start event | `shape=mxgraph.bpmn.event;html=1;perimeter=ellipsePerimeter;aspect=fixed;outline=standard;symbol=general;verticalLabelPosition=bottom;verticalAlign=top;align=center;labelBackgroundColor=#ffffff;` 50×50 | `symbol=message\|timer` for message/timer start |
| Intermediate event | same, `outline=throwing` (send) or `outline=catching` (receive) | Double circle |
| End event | same, `outline=end;symbol=general` | Thick circle; `symbol=terminate` for terminate end |
| Gateway | `shape=mxgraph.bpmn.gateway2;html=1;perimeter=rhombusPerimeter;outline=none;symbol=none;gwType=exclusive;verticalLabelPosition=bottom;verticalAlign=top;align=center;labelBackgroundColor=#ffffff;` 50×50 | `gwType=exclusive\|parallel\|inclusive\|complex` |
| Sequence flow | `edgeStyle=elbowEdgeStyle;html=1;endArrow=blockThin;endFill=1;` | Solid, filled thin arrow |
| Conditional flow | same + `startArrow=diamondThin;startFill=0;startSize=10;endSize=6;` | Hollow diamond at source |
| Default flow | same + `startArrow=dash;startFill=0;startSize=6;endSize=6;` | Tick at source |
| Message flow | `dashed=1;dashPattern=8 4;endArrow=blockThin;endFill=1;startArrow=oval;startFill=0;startSize=4;endSize=6;html=1;` | Dashed, only **between** pools |
| Data object | `shape=mxgraph.bpmn.data2;size=15;html=1;verticalLabelPosition=bottom;verticalAlign=top;align=center;` 40×60 | Dashed dotted-arrow association |
| Annotation | `html=1;shape=mxgraph.flowchart.annotation_2;align=left;labelPosition=right;` | Open bracket + dashed line |
| Layout | LR inside lanes, events/gateways vertically centered on the flow line | Sequence flows never cross pool borders; message flows never stay inside one |

**Best for:** Executable or auditable business processes with typed events, tasks, and gateways, and message exchange between participants in separate pools.

**Budget:** At most about 15 flow nodes and 5 lanes per pool; move detail into a collapsed subprocess beyond that.

**Anti-patterns:**

- Sequence flows that cross a pool border: between pools use message flows.
- Gateways without labelled outgoing flows, or a gateway that both splits and merges.
- A process with no start or no end event.

**Templates:**

- No template yet: start from the styles above.

## Network Topology

Generic vocabulary is the `mxgraph.networks` library — one shared style prefix, per-element `shape=`. For **vendor-specific** icons (Cisco `mxgraph.cisco19`/`cisco_safe`, rack `mxgraph.rack`, cloud vendors), run `python3 scripts/shapesearch.py "<vendor> <device>"` instead.

Shared prefix (every node below): `fontColor=#0066CC;verticalAlign=top;verticalLabelPosition=bottom;labelPosition=center;align=center;html=1;outlineConnect=0;fillColor=#CCCCCC;strokeColor=#6881B3;gradientColor=none;gradientDirection=north;strokeWidth=2;`

| Element | Append to prefix | Size |
|---------|------------------|------|
| Router | `shape=mxgraph.networks.router;` | 100×30 |
| Switch | `shape=mxgraph.networks.switch;` | 100×30 |
| Firewall | `shape=mxgraph.networks.firewall;` | 100×100 |
| Load balancer | `shape=mxgraph.networks.load_balancer;` | 100×30 |
| Server | `shape=mxgraph.networks.server;` | 90×100 |
| Storage / NAS | `shape=mxgraph.networks.storage;` / `...nas_filer;` | 100×100 / 100×35 |
| PC / Laptop | `shape=mxgraph.networks.pc;` / `...laptop;` | 100×70 / 100×55 |
| Wireless AP | `shape=mxgraph.networks.wireless_hub;` | 100×100 |
| Internet / WAN | `shape=mxgraph.networks.cloud;fontColor=#ffffff;` | 90×50 |
| Zone (subnet/VLAN/DMZ) | `rounded=1;dashed=1;fillColor=#f5f5f5;strokeColor=#666666;verticalAlign=top;fontStyle=1;container=1;` | Container; label = CIDR / zone name |
| Physical link | `html=1;endArrow=none;strokeWidth=2;` | Plain line; label = interface/VLAN |
| Logical/VPN link | `html=1;endArrow=none;dashed=1;` | Dashed |
| Layout | TB by tier: Internet → edge (router/firewall) → distribution (switch/LB) → servers/clients | Group each subnet in a zone container; label links with CIDR/port |

**Best for:** Physical or logical networks: devices, links, subnets, VLANs, and security zones from the internet edge down to hosts.

**Budget:** At most about 15 devices and 4 zones per page, drawn top to bottom by tier; split per site or per zone beyond that.

**Anti-patterns:**

- Unlabelled links: give each the interface, VLAN, or CIDR it carries.
- Hosts floating outside any zone container.
- Mixing vendor icon sets with the generic `mxgraph.networks` shapes on one page.

**Templates:**

- No template yet: start from the styles above.

## Cross-Functional Flowchart (Swimlane)

A flowchart split by **who does what** — one lane per role/department. Node vocabulary reuses the Flowchart preset below; only the container skeleton differs.

| Element | Style | Notes |
|---------|-------|-------|
| Pool (process) | `swimlane;html=1;childLayout=stackLayout;horizontal=1;startSize=30;horizontalStack=0;resizeParent=1;resizeParentMax=0;collapsible=0;` | Outer container, label = process name |
| Lane (role) | `swimlane;html=1;startSize=30;horizontal=0;collapsible=0;fillColor=none;` | Child of pool, one per role/team/system |
| Steps | Flowchart preset styles (Start/End, Process, Decision, I/O) | Each step's `parent` = its lane id; coordinates relative to the lane |
| Handoff edge | `edgeStyle=orthogonalEdgeStyle;html=1;rounded=1;` | Edges crossing lanes are the handoffs — the diagram's point |
| Layout | LR flow inside horizontal lanes; time flows left → right | Keep each step inside its actor's lane; ≥160px horizontal spacing |

**Best for:** Cross-functional processes, RACI-style flows, vendor handoffs, and multi-team shipping workflows, where who owns each step is the point.

**Budget:** At most 5 lanes, 9 steps, and 2 accent elements.

**Anti-patterns:**

- Lanes without labels.
- A step drawn across two lanes: pick one owner.
- Arrows that snake back and forth: reorder the steps so the flow runs mostly left to right.

**Templates:**

- `templates/swimlane.drawio` (vertex budget: 30): a post moving through author, reviewer, editor, and CI/CD lanes with a handoff, a revision loop, a deploy trigger, and a focal deploy step.

## Flowchart (enhanced)

| Element | Style | Notes |
|---------|-------|-------|
| Start/End | `ellipse;whiteSpace=wrap;html=1;fillColor=#d5e8d4;strokeColor=#82b366;` | Green oval |
| Process | `rounded=0;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;` | Blue rectangle |
| Decision | `rhombus;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;` | Yellow diamond |
| I/O | `shape=parallelogram;perimeter=parallelogramPerimeter;whiteSpace=wrap;html=1;fillColor=#ffe6cc;strokeColor=#d79b00;` | Orange parallelogram |
| Subprocess | `rounded=0;whiteSpace=wrap;html=1;fillColor=#e1d5e7;strokeColor=#9673a6;` + double border | Purple |
| Yes/No labels | `value="Yes"` / `value="No"` on decision edges | Always label decision branches |
| Layout | TB, 200px vertical gap | Decisions branch LR, merge back to center |

**Best for:** Decision logic, algorithms, user-facing "Should I…?" flows, onboarding routing, and support-triage trees.

**Budget:** At most 9 nodes, 12 edges, 3 exits per decision, and 2 accent elements.

**Anti-patterns:**

- A decision with 4 or more exits: refactor into nested decisions.
- Unlabelled decision branches.
- Fill colour as the only cue for node type: the shape carries the type, colour reinforces it.

**Templates:**

- `templates/flowchart.drawio` (vertex budget: 20): a two-decision "should this become a skill?" flow with labelled yes/no branches, one terminal per outcome, and a focal happy-path end.
