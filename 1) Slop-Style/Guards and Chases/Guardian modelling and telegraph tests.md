# Guardian modelling and telegraph tests

![Low dark silhouette with bright contact details](https://breakstealegg.wiki/images/gameplay/zone-7.webp)

This frame shows a guard close to the ground, broad across the screen, with clustered wedge-like segments along its back. Pale claws extend into clear silhouette. Its eyes occupy a small high-contrast region, and a large alert tag floats above it. The Candy frame uses a long green guard with more vertical movement potential against a pink floor. Forest uses a white upright mass. Build each posture around the expected player view and attack direction. [Hell, Candy and Forest captures](https://breakstealegg.wiki/zones/)

## Model a distinct Nuclear guardian

Use three primary volumes for an original inspection walker: torso with a broad faceplate, two grounded legs with visible knees, and asymmetrical side housing. The lower silhouette should remain visible behind a target. Keep shoulder attachments wide enough to distinguish it from a player. Give the faceplate a green status band and design an alert pose that changes the body angle. In the idle frame, move the visor toward the lane. On alert, rotate the head first, open side shutters and lean toward the route. Use a short sound with a distinct attack onset. A visible state change should work when local VFX is reduced.

For a quadruped alternative, use shoulder and pelvis supports, leave a gap beneath the belly and choose one silhouette detail beyond the head. Check front and rear footprints. Test jaw and fins for intersections in a sprint pose. Keep a deliberately chosen collision proxy and test agreement with visible contact at different angles. Distinguish idle, alert, pursuit and reset in each clip. [Recorded Break pickup-to-chase sequence](https://playsurge.gg/breakdowns/break-and-steal-an-egg)

For review record eye-height footage with guard moving left, right and straight toward camera. Validate visibility from nearest and deepest pickup positions. Add the route and timing tests from [[Guard pursuit tuning and playtest]]. The guard should remain recognizable as a flat silhouette, its alert should read from behind, and its attack bounds should match what a player can infer from its motion.

Target look and attack timing from the owner's videos: [[Studded creature style bible]].
