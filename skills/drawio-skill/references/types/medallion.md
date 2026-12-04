# Medallion

## Best for

A multi-tier data store where each tier has a quality level, a tool, a format, and a writer: raw, anonymized, staging, aggregated, archive. The promotions between tiers and the write paths (SQL, notebooks) are the story.

Prefer Data flow when the question is who does what at each step, and Architecture when the services matter more than the tiers.

## Layout conventions

- One column per tier, left to right in promotion order: `swimlane;startSize=50;rounded=1;fontStyle=1;fontSize=16;` with a `primary` header and white body (`swimlaneFillColor=#ffffff`), 220px wide with 40px gaps.
- Inside each tier, two child text cells: the dataset name (monospace, centred) and the Tool / Format / Writer fields, then an `E-COMMERCE EXAMPLE` block with two concrete payload lines.
- Promotions are curved edges above the tiers (`curved=1` with two waypoints 80px above the tops), pinned at distinct top points (1/3 in, 2/3 out), labelled in short uppercase verbs with `labelBackgroundColor=#ffffff`.
- One focal tier in `accent` (header, stroke, dataset, example) and its incoming promotion in the accent stroke. The archive tier is cold: `neutral` fill and `dashed=1`, and so is its lifecycle edge.
- Path cards below the tiers: a rounded white card with a small monospace tag (`SQL PATH`) and a bold method plus one line of verbs.

## Budget

At most 6 tiers, exactly one focal tier, one cold tier, edge labels of 14 characters or fewer, at most 3 path cards.

## Anti-patterns

- Bidirectional or backward promotions: tiers only flow left to right.
- Cold (dashed) styling on a tier that is not an archive or retention tier.
- Path cards that describe what a tier holds instead of how data is written.
- Tiers without a concrete example payload.

## Templates

- `templates/medallion.drawio` (vertex budget: 30): five e-commerce tiers from Raw to Archive with Aggregated focal and SQL and notebook path cards.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
