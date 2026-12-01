# Plot construction, walking rigs and label density

![Steal base layout and repeated placements](https://files.bo3.gg/uploads/image/129863/image/webp-66166c1c594cc089db25ed8a92b3a029.webp)

The cross-braced fence establishes the visible border. The studded floor sets scale, while gaps in the collectible arrangement keep the foreground open. In the full-pen shot some pets are so large that they overtake the far boundary. The contrast between a quiet bay and a crowded gallery is useful. Adopt a low repeating border, a route, and clearly separated local asset labels in an original layout. [Base frame source](https://bo3.gg/games/articles/steal-an-egg-gamepasses-guide) · [Full-pen screenshot](https://bo3.gg/games/articles/steal-an-egg-pets-guide)

## Layout from asset bounds

Build a plot definition containing the outer walkable rectangle, gates, bay roots, sockets, walking loops, spawn poses and label anchors. Measure the largest supported rig's width in turn pose. Each aisle should accommodate that rig plus visible clearance and the intended avatar passing behaviour. Start with a 2-avatar-width clean public aisle and grow it from tests. Keep non-interactive trim out of the collision layer. Position the model root at bay floor and propagate through the real rig's placement logic.

On busy plots, adjust label density by state. Show owner and total at entrance. Hover, focus or proximity can reveal individual details. Give an explicitly selected pet priority over passive gains. Use a short decay window for gain bursts, clamp simultaneous effects, and use camera-safe offsets. During a return run, keep the safe line and bank confirmation higher priority than passive label spam.

When adding a tier, compare the actual playable layout at empty, half-full and full occupancy. Photograph the owner view, visitor view and view from the safe line. Test maximum scale, repeated characters, late join and reconnect after migration. Record existing bay mapping and training-machine clearance. Use [[Walking pens and upgrade tiers]] for tier art and [[Blender to Studio asset pipeline]] for mechanical scale and pivots.
