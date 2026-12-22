# Egg modelling, hatching and 2D exports

> **Look:** use [[Plunium building style]] for shapes, colours, studs and lighting. This page covers modelling steps and exports.

Start with [[Egg reference studies]]. For a new industrial egg test three distinct silhouettes before shading: upright ceramic pod with a side flange, squat ribbed alloy capsule, and thick molten shell cradled by three canted prongs. Keep one visible open area around the centre of the shell so a crack, badge or select outline has somewhere to read.

1. Use an avatar-scale blockout and check camera distance. A sample shell can start at 0.55 avatar heights tall, with its broadest width at roughly a third up the shell. Keep socket and root separate. Attach the carry grip below the centre of mass and use a separate orientation for display. Test the largest variant in a pen.
2. Split the model into shell and base parts. Put major ridges and teeth into geometry. Use texture for smaller colour fields and scuffs. Reserve high emission for a seam or core and test with labels over the actual zone floor.
3. For break-first gameplay, drive authored crack stages at 75%, 40% and 0% remaining HP for the prototype. Cap early cracks at one visually readable area. On break, clear the shell away from the camera sightline before displaying the creature. For incubate-first gameplay show placement, growth, ready and open as distinct cues.
4. Create the inventory/store PNG from the same model at a consistent 3/4 view, with transparent background and visible shell boundary after shrinking to 64 px. For a 2D world egg, choose size, orientation and render distance deliberately. Use a model or part for the interaction bounds and avoid a sprite that presents edge-on at the default camera.
5. Save the sheet with front/side/3/4, carried pose, crack stages, icon proof and reveal capture. Compare each image to both a near and a far reference view. Correct silhouette first if a tester mixes the egg families.

For Steal a Character, start with one of your existing Origins, Celebrity, Tidal, Shadow or Nuclear egg briefs. Use that egg's approved subject and graphic identity when choosing the raised motif. Use the same visible egg cue in the shop and the actual hatch. Inspect [[Hatch and reward effects]] for timing.
