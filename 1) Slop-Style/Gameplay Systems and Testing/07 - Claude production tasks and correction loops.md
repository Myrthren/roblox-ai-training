# Claude production tasks and correction loops

This file turns the research into executable work. Use [[05 - Visual benchmark and asset recipes]] for promotional art, eggs and creatures; [[06 - World and interface construction]] for maps and UI; [[02 - Comparative reverse engineering]] for gameplay systems. Reference facts are linked in each note. The target is an original Plunium game with comparable production quality.

## How to accept a task

Before building, write a one-page task card:

```text
Target game and current build:
Requested object or gameplay loop:
Exact normal gameplay entry point:
Platform and minimum viewport:
Existing relevant models/scripts:
Reference URLs and capture dates:
Observed visual properties:
Unknown properties requiring a live screenshot:
Distinct original silhouette/theme/content:
Deliverables:
Acceptance screenshots and gameplay test:
```

Retrieve the relevant references and inspect the existing workspace. If a screenshot link fails, find a verified same-game replacement and record the change. If the repository and open Studio build differ, inspect both and record which one will be edited. Do not substitute a similar-title Roblox game because its description matches.

## Task A — one premium egg from concept to functioning hatch

**Input:** zone theme, rarity, avatar scale, intended location, reference image, creature pool and whether players carry or break the egg.

**Output:** concept sheet, Blender/Studio source asset, import-ready model, hit/open states, material palette, nest, collision, interaction scripts and before/after screenshots.

1. Screenshot reference at full size. Trace only abstract proportions: base oval, top taper, nest scale and dominant accent position. List reference-specific elements to replace with original motifs.
2. Draw three silhouettes on one page. Test against the avatar and two other zone eggs, both coloured and monochrome. Choose the most recognizable variant.
3. Build shell and nest separately so shell motion and crack animation do not move the ground contact. Model primary raised motif in geometry; surface scratches and tiny pattern can use texture. Make pivot and orientation explicit.
4. Make a low-cost intact mesh plus progressively damaged variants. For carry-first gameplay, add a secure grip and incubator variant. For break-first gameplay, trigger localized impact, new crack state and eventual release. Do not fake an egg breaking if hit registration does not occur.
5. Prepare reveal choreography: anticipation, crack, shell separation, silhouette pause, rarity/weight/income callout, then control return. Keep the reward unobscured during the first readable beat.
6. Connect server state. Once broken/claimed, reject duplicate hits and claims. Save the resulting pet identity before its animation begins.
7. Capture a comparison grid: reference, new intact egg at reference-like camera, normal gameplay view, hit state, reveal state, phone view. Iterate on shape, colour separation and scale before extra effects.

**Reject if:** only the texture changed from a default egg; the nest floats; the shell is recognizable only up close; the carried item clips the avatar; the animation and server roll can disagree; impact feedback is identical at each stage.

## Task B — creature or character with premium 3D detail

**Input:** biome and role, body plan, reference mood board, rarity, maximum size, intended locomotion and pen/carry constraints.

**Output:** silhouette options; front, side, back and three-quarter orthographic sheet; rigged mesh; material set; idle and movement; game-ready import; pen screenshot and mobile capture.

1. Place the avatar and a representative pen cell next to the model blockout. Draw anatomy axes and keep the same head/torso/limb relationship across all views.
2. Identify one strong hook visible at distance: unusual head outline, wing architecture, appendage, equipment or body shape. Avoid decorating a standard block character until the hook is clear.
3. Model clothing and accessories in real volume where the design calls for 3D garments. Use thickness, layered seams and believable attachment. Flat catalog clothing is unsuitable when the intended visual reference has raised armour or fabric layers.
4. Make eyes, face and mouth obey the actual head geometry. Inspect symmetry and the side profile. Check expressions in neutral and moving poses.
5. Add primary materials, then one controlled accent effect. Test the creature unlit, in hub lighting and in the most saturated zone. Keep silhouette recognizable after mutation colour/effects.
6. Rig and animate at intended speed. Check planted feet, hover clearance, tail intersections, accessory wobble and contacts with pen boundaries. Offset idles between duplicates.
7. Test a full pen with a mix of sizes. Verify income label anchoring, camera occlusion and animation cost.

**Reject if:** proportion sheet contradicts the model; key features are flat decals; faces drift between views; any rig piece floats; bloom hides shape; the player cannot identify the pet from the normal gameplay camera.

## Task C — one complete zone

**Input:** established map topology, location after previous zone, theme, desired Speed/risk band and asset budget.

**Output:** playable graybox, themed entrance, landmark, 2–3 egg designs, nests, guardian, safe return route, UI trigger, screenshots and route video.

1. Draw a route diagram. Mark entry, first view of the zone, egg cluster, guard patrol, cover/escape choices and return line. If the previous zone's player can see too much of this zone's detail, improve silhouette and atmospheric separation.
2. Graybox all collisions and run the entire loop using an avatar at the intended Speed. Test low Speed, target Speed and high Speed. Time outward path, break/take interaction and pursued return. Record where visibility or clipping fails.
3. Place a massive landmark and guardian before any minor rocks or vegetation. Give them coherent material language. Create two unmistakably different egg silhouettes.
4. Dress three spatial layers and choose a lighting hierarchy. Do not fill the route with props solely to increase detail count.
5. Integrate guard warning, chase and retreat, with animation and sound. Make pursuit visible from a safe observation position.
6. Integrate HUD states and bank event. Verify successful and failed run, death, dropped item, disconnect and full pen.
7. Capture the same five camera positions under final light: previous zone looking in, sign/entry, egg cluster, guardian confrontation, return line. Compare to a dated source frame and record the design differences.

**Reject if:** zone only differs by floor colour; guardian starts chasing without readable cue; sign is unreadable at actual Speed; eggs appear scattered without clear target; all major geometry sits on one visual plane.

## Task D — icon and thumbnail

**Input:** finished hero/game assets and exact intended player action.

**Output:** generation prompt and source references, optional Blender scene/renders, selected AI-generated square icon and wide thumbnail, 96 px and feed-width previews, two rounds of annotated comparison.

1. Write a single sentence describing the action shown, for example “a player breaks a relic egg while a mechanical guardian wakes.” If the image shows multiple unrelated moments, simplify.
2. Storyboard six thumbnails as black shapes. Give each a visible player, reward and risk. Choose two distinct camera angles. Compare with both studied games' media in [[05 - Visual benchmark and asset recipes]].
3. Generate final art from actual game asset references, optionally using posed Blender renders to guide anatomy and contact. Control pose, eye line and tool direction. Bring reward into foreground and make threat legible in rear plane. Raw Studio screenshots are references, not final promotional art.
4. Add environment motif only where it strengthens the story. Aim for a distinct game identity, not a recreation of an observed thumbnail.
5. Inspect icon at small size, wide thumbnail at card width and phone crop. Reject unreadable typography, cropped limbs/egg, merged silhouette and excess glow.
6. Save prompts, selected and rejected iterations, optional Blender sources and finals. Record the visual comparison and exact final filenames.

## How Claude should report progress

```text
Observed source reference:
Original design decision:
Built files and Studio instances:
Gameplay state implemented:
Screenshots at normal camera:
Mobile comparison:
Tests passed:
Remaining mismatch and next correction:
```

A response that lists assets without screenshots, gameplay test or comparison is a progress update, not completion. A polished reference sheet alone is not a game-ready asset. If Claude lacks access to Blender or Roblox Studio, it should deliver the strongest possible source file/specification and state exactly which implementation and in-game checks remain.

## Defect correction cycle

| Defect seen in comparison | Likely layer | Fix first | Recheck |
| --- | --- | --- | --- |
| Character feels disproportionate | Blockout/rig | Head-torso-limb ratios and joint positions | Front, side and action pose |
| Zone feels empty or repetitive | Composition | Landmark, height variation, prop grouping | Previous-zone view and egg cluster |
| Egg looks generic | Silhouette and motif | Crown, seam and nest geometry | 64 px silhouette and gameplay view |
| Thumbnail feels artificial | Pose/lighting/composition | Contact, gesture, shadow and focal hierarchy | Small-card preview |
| UI blocks gameplay | State hierarchy | Hide or reduce irrelevant controls | Break, carry and phone views |
| Guardian feels unfair | Telegraph/route | Warning animation, clear exit, collision | Failed and successful escape video |
| Profitable pet is invisible | Pen staging | Scale, light, bay and label | Full-pen normal camera |

After each change, capture the **same camera and UI state** again. Change one major layer at a time, then reassess. Stop when all primary-action and hero-asset categories in [[03 - Production specification for Claude]] meet the quality rubric.

## Prioritization

For a new game, complete one polished play loop and one excellent icon before expanding to ten zones or a large character roster. Spend initial production effort on player journey, the first egg, the first creature, a frightening but fair guardian, a satisfying bank/hatch moment and readable mobile UI. Expand asset families through the established recipes after that slice passes review.
