# Axonometric plan

## Best for

One floor or one site seen from above at an angle, with what stands on it: an office floor and its rooms, a campus and its buildings, a warehouse and its zones, a store layout. Use it when the reader needs to see rooms or buildings in relation to each other in a single view.

Prefer Exploded axonometric when parts of one object are pulled apart along an axis, Nested for containment without geography, Deployment for where software runs, and a table for a list of rooms and capacities.

These templates are lower fidelity than the axonometric source: draw.io has no arbitrary-footprint prism, so walls, furniture, racks, roads, and trees are not drawn, and each room is a square block centred in its footprint.

## Layout conventions

- One plate: `shape=isoCube2;backgroundOutline=1;isoAngle=15;fillColor=#f5f5f5;strokeColor=#666666;`, 760 wide and about 0.48 x width + 20 high (a 20px slab). Everything stands on it.
- Each room or building is an `isoCube2` block at the same `isoAngle=15`, `fillColor=#ffffff;strokeColor=#666666;`, height 30px for rooms (walls cut at desk height) and to scale with each other for buildings. Blocks are placed by projecting the room centre onto the plate's top face and never overlap each other's footprint.
- Add blocks back to front (far corner first) so nearer blocks paint over farther ones.
- Each block's tag is a child cell of the block: `rounded=0;fillColor=#ffffff;strokeColor=#666666;` with the bold name and a 10px `#666666` sublabel in its value. Because the block is the tag's parent, the block counts as a container and the validator does not flag it against the plate. Tags stay horizontal; pin a narrow block's tag to its base when neighbouring tags would collide.
- Exactly one focal room or building: block `fillColor=#ffe6cc;strokeColor=#d79b00;` and tag `fontColor=#d79b00`. A bottom strip holds the focal swatch and one italic note saying why it is focal.

## Budget

At most 6 rooms or buildings on one plate, exactly one focal. Names of one or two words, sublabels of about 16 characters.

## Anti-patterns

- Tall blocks that hide the rooms behind them; keep room blocks low.
- Blocks that overlap on the plate or hang past its edge.
- Tags tilted onto the floor plane, tags that overlap, or a numbered key under the figure.
- Accent on more than the one focal room or building.

## Templates

- `templates/axonometric-plan.drawio` (vertex budget: 20): office floor with open office, meeting room (focal), kitchen, lobby, and booth.
- `templates/axonometric-plan-campus.drawio` (vertex budget: 20): campus site with six buildings tagged by phase, the library focal.
- `templates/axonometric-plan-coffee-shop.drawio` (vertex budget: 20): coffee shop with entrance, espresso bar (focal), seating, kitchen, and restroom.
- `templates/axonometric-plan-warehouse.drawio` (vertex budget: 20): fulfillment floor from receiving through storage, pick zone, and packing (focal) to shipping.

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
