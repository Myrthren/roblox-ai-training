# Production specification for Claude

Use with [[01 - Evidence and annotated visual references]] and [[02 - Comparative reverse engineering]]. The goal is a playable, polished **original** Roblox production informed by the observed craft of both games. Numbers below are iteration defaults, not measurements of the reference games.

## Task execution contract

1. Confirm target game, existing Roblox Studio hierarchy, design references, intended platform and requested deliverables. Inspect the existing project before changing scripts or assets.
2. For each assigned asset, open the actual image in the reference note. Produce a short observation sheet. Label visible facts and guesses. Name the unique design choices for this game.
3. Prepare the smallest complete vertical slice that proves the loop. Show key interfaces and models in a review sheet before expanding to variants.
4. Build the asset and functional implementation. Never leave a visual placeholder in a finished deliverable.
5. Capture at least one gameplay-camera screenshot and one mobile-scale screenshot for each completed scene or interface. Compare them against the reference for silhouette, scale, contrast, materials, density, feedback and legibility.
6. Test the normal game entry point and failure paths. Report evidence of completed behaviour and any remaining visual or functional differences.

## 1. Art direction and modular asset recipes

### Egg family

- **Brief:** a readable reward object with a common egg grammar and a unique zone identity.
- **Blockout:** simple egg volume readable as an egg against sky and floor; establish nest/stand and contact shadow. Check scale against player before ornament.
- **Design:** choose one dominant motif (branch, mineral, fabric, mechanical, celestial), one structural feature (ridge, crown, embedded gem, split shell), and two colour masses. Make the silhouette different from neighbouring egg families. Avoid relying on hue alone.
- **Materials:** shell with controlled roughness and broad highlight; separate accent material; an optional low-intensity emissive element for high tier. Keep saturation local to the focal feature.
- **Break version:** author intact, hairline crack, branching fracture and opened states or an equivalent progressive decal/mesh sequence. Align collision and hitbox with visible shell. Place sparks/debris at hit point and use distinct sound for material.
- **Hatch version:** shell movement reveals a pet silhouette, rarity burst and name label. Show result before particles obscure it. Resume player control predictably.
- **Checks:** three-quarter camera, distant gameplay camera, thumbnail view, bright daytime and low-light scene. At least one unique egg remains identifiable in grayscale.

### Creature and pet family

- Begin with a 2D silhouette sheet for 6–8 candidates. Select varied body plans. The defining shape should survive when rendered as a flat colour at the game's normal pet viewing distance.
- Block model with clear head, torso, major appendages, contact points and tail or other signature feature. Assess proportions against the Roblox avatar and the maximum pen spacing.
- Use geometry for high-value features, such as a crest, tusks, fins, layered clothing or lantern. Reserve texture for secondary patterning. A painted face alone should not bear the entire character identity.
- Create deliberate expression through eyes, brows, mouth and pose. Keep facial components on the correct surface and visible in movement. Test from front, side and three-quarter angles.
- Rig idle, walk or bob, carried pose and reveal. Keep pet clear of ground, fence, other pets and interface labels throughout size variants.
- Mutation treatment should layer on top of an already legible base model: local colour change, secondary particles and a small distinguishing accessory or emissive feature. Avoid replacing the entire creature with bloom.
- Performance check at a full pen: animate multiple instances, inspect network ownership and client cost, reduce particle count and mesh complexity by distance as appropriate.

### Guardian and zone

- Draw a single silhouette landmark and one guardian silhouette before placing decorative props. Write a three-word identity for the zone and assign palette, materials, egg motif, environmental motion and guardian cues.
- Build travel path from safe entrance to egg and back; provide alternate escape route if the gameplay expects counterplay. Keep hazard, guardian and eggs visible from at least one safe vantage point.
- Use layered scene construction: readable ground, medium-scale set pieces, large landmark, then sparse small props. Keep collision honest, corners traversable and eggs unobscured.
- Guardian animation states: idle patrol, warning, chase, loss and return. Distinguish them through body language, sound and limited VFX. A player should understand the pursuit trigger without a tutorial paragraph.
- Compare entrance, egg cluster, guardian interaction and safe return screenshots against the reference collection. Each zone should still look different with its UI hidden.

### Treadmill and pickaxe

- Treadmill: position feet on moving belt, add readable active direction, flanking structure and per-step feedback. Upgrade changes at least silhouette plus material or motion, and changes the displayed gain honestly.
- Pickaxe: design ergonomic hand placement, readable swing anticipation, clear impact frame, contact sound and crack/HP feedback. Upgrade changes head profile and effect, not only colour. Hit timing on server must match the visible impact.
- Tools should use generated original meshes/textures and be scaled for the game's avatar rig. Test animations at normal move speed, with poor ping and while turning.

### HUD and menus

- Persistent HUD shows relevant currencies, Speed and primary navigation. Action HUD changes between **approach**, **break**, **carry**, **hatch** and **pen** states. Use a single clear primary action in each state.
- Visual hierarchy: event or status at top, navigation at side, current action near interaction, resources near bottom. Do not allow large promotional UI to hide the egg, guard or route.
- Icons use a consistent outline weight, value contrast and corner/lighting treatment. Test at actual rendered size, not only source resolution.
- Number formats need consistent abbreviation and precision. Display income per second beside the collectible and total income in the base. Countdown labels include units and update accurately.
- Shop cards show item silhouette, effect and price with a distinct equipped/locked/purchasable state. Index shows completion, source zone and reward claim state.
- Use Roblox scale/offset constraints and safe areas. Manually check 16:9 desktop and narrow mobile viewport. Touch controls must remain reachable while carrying and interacting.

### Icon and thumbnail workflow

1. Produce three small black-and-white compositions using **original** characters and assets. One should present the main action; one should show risk; one should show a rare reward.
2. Establish foreground subject, target and background guardian as three separate value planes. Check the icon at approximately 96 px and the thumbnail at card width.
3. Render with a clear gesture, face and focal object. Move nonessential labels out of the path between tool/player and egg. Use text only where it adds a specific value or action.
4. Draw or render lighting and shadows consistently. Prevent tangencies between tool and head, egg and arm, guardian and horizon.
5. Test a saturated and a desaturated preview. Keep focal action visible even when colour is removed. Compare with the linked Break icon and wide thumbnail in [[01 - Evidence and annotated visual references]].
6. Export square icon and widescreen thumbnail according to the current Roblox upload requirements verified at delivery time. Record source files, renders and final crop.

## 2. Gameplay architecture

**Server owns:** inventory, egg eligibility, hit validation, hatch roll, carry state, guard contact, deposits, currency, upgrades, purchases, index progress and saving. Client displays prediction/animation with server-confirmed results.

**Proposed state flow:**
`Idle → Breaking → Preview → Carrying → Deposited`, with `Interrupted` and `Expired` transitions from active stages. For take-first gameplay use `Idle → CarryingEgg → Incubating → Hatched → Placed`. Define exact ownership and expiry for each object.

- An egg hit is accepted only while the player is close, equipped with the required tool, eligible for that egg, under a server cooldown and targeting an intact egg. Server decrements HP once and broadcasts the new crack stage. Duplicate RemoteEvent delivery must not double-break or duplicate rewards.
- Hatch roll is committed once server-side with a stable result record. Revealing animation can retry without rerolling.
- Carry item has an unambiguous owner, origin, expiry and state. On disconnect, death, timer expiry, guard hit or drop, resolve the item once. Depositing changes carry state, inventory/pen state and currency generation coherently.
- Money accrual uses saved ownership and elapsed time or another consistent server-side method. Enforce a cap and document offline earnings semantics if present. Avoid client-authoritative cash events.
- Guard target acquisition, safe-zone boundary and return behaviour must match visual telegraphs. Validate placement and prevent a chase through protected plots unless deliberately designed.
- Persist player unlocks and unique reward IDs. On retry, an already deposited item cannot pay again. A full pen should produce an explicit choice or safe storage, never silent loss.

## 3. Tuning worksheet for the first vertical slice

Use local metrics, then revise after playtesting. These are proposed **prototype targets**, not copied game values.

| Measure | Initial target | How to validate |
| --- | --- | --- |
| Time to discover first egg | under 20 seconds | New account, no instruction |
| Time to first hatch/deposit | under 90 seconds | New account, including one failed attempt |
| Reaction to hit | same visible frame or next frame | Record impact video at normal and high latency |
| Zone landmark readability | identify at normal camera distance | Hide labels and ask a tester |
| First guard warning | visible and audible before chase | Record safe approach and theft |
| Income feedback | immediately after successful placement | Observe HUD and pen label together |
| Mobile legibility | main action and target remain visible | Check narrow device emulator |
| Error recovery | no reward duplication or loss | Repeat disconnect/death/full-pen cases |

Avoid assigning copied prices, odds or gate values. Model the economy as a spreadsheet first: expected runs per upgrade, time to break, travel time, survival rate, earnings per pen slot and expected hatch value. Tune each knob independently and verify the result in actual play.

## 4. Visual acceptance rubric

Score each category 0–3: 0 absent, 1 vague, 2 readable, 3 clearly polished. Require at least 2 in every category and 3 for the primary action and hero asset before calling a slice complete.

| Category | Evidence for a score of 3 |
| --- | --- |
| Hero silhouette | Egg, creature and tool recognizable without label at actual camera distance |
| Composition | Player, reward and risk form a readable focal sequence |
| Modelling | Clean proportions, purposeful geometry, no obvious clipping or floating |
| Materials and lighting | Distinct surface responses, grounded contact, controlled glow |
| Animation and feedback | Action, impact, reveal and pursuit align to server events |
| World identity | Landmark, zone palette, props, eggs and guardian belong together |
| UI | One obvious action per state; text and buttons legible on mobile |
| Commercial art | Original icon/thumbnail communicate game verb at small size |
| Reliability | Deposit, payouts, upgrades and saves work under retries and failure |

## 5. Ready-to-paste Claude brief

> Read `1) Slop-Style/00 - Start here.md`, the visual reference note, reverse engineering note and this specification. Inspect the current Roblox project and the cited reference images. Build an original vertical slice for [game and zone]. First report what is directly visible in references, what is uncertain and the unique designs you will create. Make a visual asset plan for one egg, one creature, one guardian, the hub and one action-state HUD. Implement the complete playable loop through the normal entry point with server-authoritative rewards. Capture desktop and mobile gameplay views beside source references. Review silhouette, proportions, environment depth, interaction feedback and legibility; correct deficiencies before declaring completion. Report working features, screenshots, tests and remaining limitations.

## Research trail

[Official Steal game](https://www.roblox.com/games/140065639004110/Steal-An-Egg) · [Official Break game](https://www.roblox.com/games/114326934417838/Break-and-Steal-an-Egg) · [Break icon/thumbnail capture](https://robipedia.com/game/break-and-steal-an-egg-10765288803) · [Break starter screenshot](https://bloxron.com/break-and-steal-an-egg/beginner-guide) · [Steal pen and pet screen](https://bo3.gg/games/articles/steal-an-egg-pets-guide) · [Steal incubator screen](https://bo3.gg/games/articles/steal-an-egg-gamepasses-guide) · [Break dated UI capture](https://playsurge.gg/breakdowns/break-and-steal-an-egg).
