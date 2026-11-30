# Slop-style game production — research index

> Scope: visual and system analysis of **Steal An Egg** (and Collect Rare Pets, Roblox place 107778070777162) and **Break and Steal an Egg** (ILGames x Eggs, place 114326934417838). Research checked 2026-11-30. This is a production reference for original Plunium games. Reproduce the level of craft and the broad design vocabulary while designing distinct characters, icons, eggs, maps, names and artwork.

## Start here

1. [[01 - Evidence and annotated visual references]] provides direct links to source screenshots, what is visible, and the design decisions that can be inferred.
2. [[02 - Comparative reverse engineering]] explains each game's observable loop, progression and quality mechanisms. Treat dated game details as snapshots.
3. [[03 - Production specification for Claude]] converts those observations into instructions, workflows, acceptance criteria and a ready-to-use task brief.\n4. [[04 - Footage audit and screen inventory]] adds timed gameplay observations for both games and a screen-by-screen reconstruction checklist.
5. [[05 - Visual benchmark and asset recipes]] embeds selected reference images and specifies how to build original icons, thumbnails, eggs and creatures.
6. [[06 - World and interface construction]] turns the observed hubs, corridors, zones and HUD into a build sequence and screen states.
7. [[07 - Claude production tasks and correction loops]] contains ready-to-assign briefs with deliverables, rejection criteria and repair steps.
8. [[08 - Nine-zone visual atlas]] embeds dated Break and Steal an Egg zone frames with source-grounded labels and Plunium design translations.

## Source confidence and limitations

- **Official**: the Roblox experience pages establish the creators and the advertised gameplay. They do not establish hidden scripts, asset topology, exact dimensions or retention results.
- **Visible screenshot**: inspect the linked frame directly; any shape, layout and colour observation in these notes is tied to a particular frame. Screenshot composition may differ by platform, camera angle, event or update.
- **Third-party guide**: useful for descriptions and dated UI snapshots. Conflicting zone labels and mutation numbers exist across guides. Verify current values in the live game before using them as balance data.
- **Design inference**: a hypothesis about why the presentation works. Use it as a production experiment, not as an assertion about the developers' intent.
- No live Roblox Studio inspection, asset export, mesh measurement or controlled device test was performed for this research. All numeric dimensions and timings in the production specification are **proposed starting points**, to be tuned in Studio.

## Core comparative distinction

| Question | Steal An Egg | Break and Steal an Egg |
| --- | --- | --- |
| Initial action | Take an egg from a pet or another player | Strike a world egg with a pickaxe to reveal an animal, then carry it out |
| Risk | Traversal and theft while transporting an egg | Egg-breaking time followed by a guarded, timed escape |
| Home display | Incubate eggs and present income-producing pets in pens | Place animals in a pen and display income-producing collection |
| Training | Treadmill Speed and base upgrades | Speed training, trails and pickaxe Power |
| Extra choice | Rarity, size and mutation compound a hatch's value | Pickaxe strength, break time, hatch quality and safe return determine a run |

The two official descriptions support these broad mechanics. Interface details and later additions come from the dated third-party captures in the companion notes.

## Assign a task

- **Create an egg or pet:** read 01 → 05 → 07 task A or B; use 03 for quality checks.
- **Create a zone or hub:** read 01 → 02 → 06 → 07 task C.
- **Create an icon or thumbnail:** read 01 → 05 → 07 task D.
- **Implement gameplay or UI:** read 02 → 03 → 04 → 06. Verify through Studio's normal game entry point.

## How Claude should use this section

- Select the relevant task, then retrieve the reference image and the matching production recipe. Make an observation sheet before building.
- Identify invariant qualities: readable action at a glance, clear zone silhouettes, playful saturated colour, visibly collectible rewards, obvious risk, instant feedback and differentiated upgrades.
- Produce an **original** asset sheet with front, side, rear and material callouts. Build one vertical slice: hub, first zone, one egg type, one guard, one reward, one pen and one upgrade. Review at gameplay camera and mobile size.
- Attach screenshots of the implemented result beside the corresponding references and write specific differences. Fix silhouette, scale, materials, lighting, UI density and feedback before making variants.
- If a claim is not visible or supported, mark it as a hypothesis and request a current capture instead of inventing exact settings or values.

## Sources

- [Steal An Egg official Roblox page](https://www.roblox.com/games/107778070777162/Steal-An-Egg)\n- [Dated gameplay footage breakdown of Steal An Egg](https://playsurge.gg/breakdowns/steal-an-egg)
- [Break and Steal an Egg official Roblox page](https://www.roblox.com/games/114326934417838/Break-and-Steal-an-Egg)
- [Steal an Egg pets and income guide, September 2026](https://bo3.gg/games/articles/steal-an-egg-pets-guide)
- [Break and Steal an Egg beginner screenshot, October 2026](https://bloxron.com/break-and-steal-an-egg/beginner-guide)
- [Break and Steal an Egg dated UI breakdown](https://playsurge.gg/breakdowns/break-and-steal-an-egg)
- [Break and Steal an Egg zone screenshots with date caveats](https://breakstealegg.wiki/zones/)
