# Exploded axonometric

## Best for

One object or system drawn as physical parts pulled apart along one axis and labelled: a device teardown, an unboxing, assembly order, or the layers of a stack when the reader should see them as parts of one thing.

Prefer Layers when nothing has a footprint or thickness (flat bands of text), Architecture when connections between components matter, and Nested for containment without an order. These templates are lower fidelity than the axonometric source: draw.io iso cubes stand in for the projected rounded prisms, and top-face detail is not drawn.

## Layout conventions

- Each part is one slab, `shape=isoCube2;backgroundOutline=1;isoAngle=15;`, 240 to 320 wide and 0.48 x width + 26 high, rounded to 10 (the iso top face takes about 0.48 of the width, leaving a 20 to 30px side face), neutral `fillColor=#f5f5f5;strokeColor=#666666;`. The cube shape shades its faces, so parts never read as outline-only boxes.
- Parts stack straight up, bottom part at the bottom, with consecutive bounding boxes touching. Siblings touch, never overlap; nothing rotates or slides sideways.
- Parts that sit side by side in the assembled object (a phone's logic board and battery, a speaker and its cable) share a level: smaller slabs placed next to each other with a 20px gap; the back part sits half a slab higher so its leader passes above the front part.
- One label per part in a single column to the right: a text cell with the bold 16px name over a 10px uppercase sublabel in `#666666`.
- Leaders are free-standing straight edges (`endArrow=oval;endSize=4;`) from the part's right edge at mid-height to 12px left of the label column. Leaders never bend and never cross a part or each other; on a shared level each part keeps its own horizontal leader.
- At most one focal part: `fillColor=#ffe6cc;strokeColor=#d79b00;`, its leader and sublabel in `#d79b00`, its name stays `#333333`. An italic note under the bottom label says why it is focal. No legend and no numbered callouts.

## Budget

2 to 5 levels, at most 6 parts, one focal part at most. Names one or two words; sublabels a few words.

## Anti-patterns

- Outline-only parts or flat rectangles: use the iso cube so faces are shaded, or switch to the Layers type.
- Unequal gaps, parts that overlap, or parts exploding along two axes.
- Labels on the parts, spread across two columns, or numbered callouts with a key.
- An exploded view of something with no physical sense of parts.

## Templates

- `templates/exploded.drawio` (vertex budget: 10): app stack (Data, Logic, Interface) with Logic focal.
- `templates/exploded-ai-stack.drawio` (vertex budget: 20): AI agent stack (Secrets vault, Tools, Skills, Agent harness, Interface) with Skills focal.
- `templates/exploded-keyboard.drawio` (vertex budget: 10): mechanical keyboard (Case, PCB, Plate, Switches, Keycaps).
- `templates/exploded-phone.drawio` (vertex budget: 10): phone teardown with Logic board and Battery on one level between Housing and Display.
- `templates/exploded-unboxing.drawio` (vertex budget: 10): unboxing (Box, Insert, Cable and Speaker on one level, Lid).

Adapted from diagram-design (MIT, github.com/cathrynlavery/diagram-design).
