# Render game assets for discovery art

Use this workflow for icons and thumbnails. **Plunium's requested final art direction is AI-generated imagery, optionally combined with Blender modelling/renders and AI editing. A raw Studio screenshot is reference evidence or a construction input, not the desired final artwork.** The published sources do not identify how their artists produced the originals. Begin with [[Measured icon art direction from three games]] or [[Measured wide thumbnail composition and hierarchy]].

## 1. Ground the artwork in the real game

Inspect the actual carrier, collectible, guard and zone before generating. Save screenshots and asset references as a visual identity sheet: face, clothing, proportions, signature parts, colour blocks and the real carry mechanic. A Studio frame may establish those facts, but is not the final thumbnail. Choose one of two final routes: **AI generation** from the identity sheet and a precise composition prompt; or **Blender + AI**, using posed model renders/depth or masks to hold geometry and hand contact while generation supplies a polished scene and atmosphere. Record which route was used. If a model is imported into Blender, retain its named revision. [Roblox capture guidance](https://create.roblox.com/docs/production/publishing/thumbnails#free-camera-mode)

## 2. Pose and select the camera

For the Blender + AI route, pose the rig and adjust camera after the grip is convincing. For the AI-only route, specify the same anatomy, grip and camera relationships in the generation prompt, then reject outputs that violate them. Set the carrier's weight-bearing foot to the ground, project the body over the supporting leg and lean the chest into travel. Use existing hold animations as reference when they match the story. For a separate render pose, constrain the collectible to the authored carry anchor and shape the supporting arms around physically reachable contact points. Check front, side and rear, then inspect the main camera. Look for fingers or block hands that penetrate the collectible. Keep the character's eyes oriented toward the destination or threat.

In a 36 mm horizontal sensor reference camera, 37–48 mm focal length gives roughly 52–41° horizontal field of view. Use this as a starting band. If the nearest hand grows unnaturally large, move the camera back and increase the focal length to restore framing. Avoid scaling the hand or head to repair a perspective issue. If using a Roblox camera, check the FOV mode and matching aspect before transcribing angles. Start near torso height for a carry. Test a low-angle and a raised ¾ camera when creature shape or route is hard to see. Build separate square and wide cameras.

## 3. Light for Roblox-style geometry

Organize one key, an environment or fill and a controlled rim. Start the key about 35–55° above the subjects from front-left or front-right. Use one broad ground shadow direction. Look at the collectable, carrier and guard in neutral grey first. A practical initial check is a lit-to-shadow region contrast of around 1–2 stops on the hero. Measure this on comparable surfaces in scene-linear values or use camera proofs. Area light power depends on size, distance and exposure. Tune it by the rendered result. Lift fill enough to read dark clothing edges. Keep rim to one side, especially on shoulders and helmets. Keep studs and hard edges visible where they define the game's look.

Compare a neutral render and saturated render in a calibrated sRGB preview. Protect detail in white faces, plastic edges and high-emission props. If all surfaces look glossy, review actual material roughness before raising exposure. Use distinct responses for matte fabric, plastic and metal. Keep background detail and lighting weaker than the point where the actor interacts with the object.

## 4. Finish and verify

Generate or edit one composition at a time. Compare the output against the identity sheet for facial structure, clothing, limb count, grip, relative scale and guard design. Rework generation or return to Blender when the source pose is wrong; never accept an invented joint or melted accessory because the lighting is attractive. Aim for intentional toy-like Roblox art with clean shapes, studs where appropriate, coherent shadows and controlled effects, without waxy skin, smeared edges or excessive glow.

- **Background** contains a truthful sky, broad ground colour and one recognizable playable landmark.
- **Character layers** retain the approved rig, outfit and accessory identity whether generated or rendered. Use per-object masks or authored passes when available.
- **Contact layer** contains coherent ground and person-to-prop shadowing.
- **Effects layer** contains at most a local action cue or aura needed by the shot. Keep the limb silhouette legible through it.
- **Text layer** contains manually typeset words, rarity or value only if useful and verified in game. Leave face, grip and focal effect clear. Give text a stable stroke and checking size. Save the editable layered file.

Save generation prompt/seed or editable image source, Blender source where used, iterations, final proofs and the reference playtest image. Do not describe a generated image as a raw Studio render. Run [[Discovery art defect checklist]] and [[Thumbnail proof sheet and release review]].
