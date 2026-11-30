# Comparative reverse engineering

This document derives reproducible **design principles** from visible screens and the official game descriptions. “Observed” means the linked source supports it. “Inference” is an interpretation for Plunium production. Game internals, exact tuning and update history are not available from screenshots.

## 1. Two playable loops

### Steal An Egg

**Official description:** take eggs from pets, hatch rare pets, earn cash from pets, upgrade treadmill/base, train Speed, steal from other players, seek rare eggs, sizes and mutations. [Official page](https://www.roblox.com/games/107778070777162/Steal-An-Egg). A September guide describes steal → bring home → hatch → place in pen → earn → buy upgrades. [Dated guide](https://bo3.gg/games/articles/steal-an-egg-pets-guide).

| Player phase | Visible promise | Necessary visual content | Original implementation requirement |
| --- | --- | --- | --- |
| Train | Speed number rises | Treadmill, step gain, next zone sign | Respond to every step and show next meaningful threshold |
| Approach | Rare egg is worth a risky journey | Distinct biome, guardian silhouette, readable egg | Expose value and threat before interaction |
| Take/carry | Prize is temporarily vulnerable | Egg held visibly, pursuit state and safe route | Show possession, failure state and destination |
| Hatch | Uncertainty resolves into a collectible | Timer, shell crack, reveal, rarity and weight | Reveal creature with unmistakable shape and legible result |
| Display | Accumulation becomes status and income | Pen, large creatures, earnings labels | Make collection observable to other players |
| Reinvest | Stronger run becomes possible | Shop/upgrade, base and device change | Upgrade should affect play and world appearance |

**Inference:** the display pen converts an abstract inventory into a spectacle. A rare or huge pet is content for its owner and nearby players. Size and mutation variants give repeat hatches a reason to exist; the player compares value per limited slot. The guide reports 106 pets across 11 biomes as of September 2026, which is a dated content snapshot, not a production target. [Guide](https://bo3.gg/games/articles/steal-an-egg-pets-guide).

### Break and Steal an Egg

**Official description:** break eggs to hatch animals, steal them past guards, place them in a base, upgrade Speed and pickaxe, complete the Index. [Official page](https://www.roblox.com/games/114326934417838/Break-and-Steal-an-Egg). A beginner guide records training Speed, striking a Forest egg and carrying a desirable hatch home before a timer expires. [Dated guide](https://bloxron.com/break-and-steal-an-egg/beginner-guide).

| Player phase | Visible promise | Necessary visual content | Original implementation requirement |
| --- | --- | --- | --- |
| Prepare | Tool and Speed can improve success | Pickaxe, power, trail, next zone recommendation | Differentiate travel gate from break difficulty |
| Break | Player action changes a physical object | Strike impact, crack growth, progress and egg HP | Every hit updates shell and indicator together |
| Decide | Hatch may be worth the danger | Revealed creature, rarity, earnings, carry limit | Give enough time to evaluate without clutter |
| Escape | Guard and other players create urgency | RUN state, route, chase telegraph, timer | Threat must be visible, audibly cued and avoidable |
| Bank | Successful risk yields repeat income | Pen placement, earnings, index registration | Confirm possession, placement and payout atomically |
| Improve | Better zones/eggs become practical | Stronger pickaxe, speed, trail and upgrades | Show what each upgrade changes during the next run |

**Inference:** the additional break action introduces time spent exposed in the zone. Tool Power and Speed provide independent upgrade goals. The red carry overlay described in the dated capture deliberately changes attention from collecting to fleeing. [UI breakdown](https://playsurge.gg/breakdowns/break-and-steal-an-egg).

## 2. Why the content reads as polished

1. **Action visible in promotional art.** Break's icon contains a clear tool-to-egg impact trajectory, and the thumbnail repeats the eggs while framing an oversized creature. See [[01 - Evidence and annotated visual references]].
2. **Reward shapes outrank surface detail.** Large pets, recognisable eggs and guardian silhouettes survive distance and low-resolution mobile views. A tiny texture cannot rescue an indistinct silhouette.
3. **A small number of strong material families.** Vivid green grass, warm wooden fence/nests, brightly coloured shell and cool glowing tool or technology create separation. Use restrained bloom so outlines and labels survive.
4. **Hierarchy across space.** Hub or pen provides safety, distant zones imply progress, guardians and egg positions make the route meaningful. Entry sign, egg label and return path are all part of the design.
5. **Collection made physical.** Pets and incubating eggs stand in arranged spaces, earning labels sit near their sources, and the Index turns each discovery into completion progress.
6. **Several feedback timescales.** Per-hit cracks and particles, per-step speed numbers, short hatch countdowns, per-run return tension, longer upgrades and event timers give the player changing goals.
7. **UI responds to context.** Shop, Index and resources persist; Auto Swing, break progress, carry urgency and hatch controls appear when relevant. Compare the dated Break UI captures and Steal incubation capture.
8. **Variation with structure.** Eggs change texture and silhouette across zones; rewards vary by rarity, size and mutation while retaining a clear common gameplay grammar. Scenery differentiates destination without changing the entire control scheme.

These are design inferences grounded in [Break icon and thumbnail](https://robipedia.com/game/break-and-steal-an-egg-10765288803), [Steal pen and pet capture](https://bo3.gg/games/articles/steal-an-egg-pets-guide), [Steal incubation capture](https://bo3.gg/games/articles/steal-an-egg-gamepasses-guide), [Break first-zone image](https://bloxron.com/break-and-steal-an-egg/beginner-guide) and [Break dated UI breakdown](https://playsurge.gg/breakdowns/break-and-steal-an-egg).

## 3. Asset anatomy and replication method

| Asset family | What to reverse engineer | How to develop a distinct original |
| --- | --- | --- |
| Egg | Overall mass, shell thickness, motif coverage, crack path, outline at distance, nest scale, hit animation | Begin with one ellipsoid silhouette, two secondary forms and one zone motif. Build authored crack stages, then distinct fracture shards and hatch VFX. Change silhouette and motif family per zone. |
| Collectible creature | Body plan, head-to-body ratio, limb count, eye placement, signature feature, idle motion, colour blocks | Draw flat silhouettes of 8 candidates at thumbnail scale. Model the strongest in three-quarter view; add a defining appendage, expressive face and idle animation. Create size variants without breaking footing or clipping pens. |
| Guardian | Height relative to player, aggression cues, facial readability, patrol space, speed telegraph | Design a new anatomy and motif for the zone. Test idle → alert → pursuit → retreat with clear audio, indicator and escape geometry. |
| Base/pen | Grid, fence height, number of occupied cells, readable earnings, public viewing angle | Place deliberately framed pedestals or plots with a walkable aisle. Test maximum creature scale and crowded states. |
| Treadmill/tool | Foot contact or swing arc, tier silhouette, impact position, upgrade feedback | Make the core interaction mechanically accurate first. Progress variants with geometry, material, light and motion changes. |
| UI | Persistent controls, state controls, icon language, number abbreviation, legible stroke, phone layout | Draft 3 state-specific wireframes. Validate tap targets and readability at the smallest supported screen before ornament. |
| Icon/thumbnail | Subject count, focal hierarchy, gesture, reward colour, environment cue, crop survival | Storyboard 3 original compositions and test small-card legibility. Render unique game assets and original typography. |

### Asset inspection sheet

For every reference, record (1) source URL and date, (2) viewpoint and crop, (3) silhouette sketch, (4) 3–5 dominant colour masses, (5) primary and secondary materials, (6) lights and emissive surfaces, (7) motion or interaction implication, (8) labels/UI, (9) unknowns, (10) a distinct original design decision. Store screenshots beside the sheet only when rights and project workflow permit; link externally otherwise.

## 4. Example original vertical slice

**Brief:** an original “Clockwork Marsh” zone for a Plunium stealing game. Amber mechanical reeds, moss-green stone and oxidised brass. A squat four-legged lantern-backed guardian watches three nest types. The hero strikes a cog-shell egg using a spring hammer; an original reed fox or brass heron emerges. These are proposed assets, not features of either studied game.

1. Hub presents one working pen, visible income, a basic treadmill and an entrance sign showing the recommended Speed.
2. Zone entrance provides a distinct landmark and keeps the first egg in view. Place the guardian so the player can see its patrol from a safe approach.
3. Hammer impact advances shell crack and progress; on release, a pet preview gives rarity and income before carry.
4. Carry state shows a route arrow and danger cue. The guardian responds with a readable pause and chase. Success deposits the pet, updates index and income in one server-authoritative operation.
5. Pen shows pet idle, grounded shadow and readable earnings. The next upgrade changes both visible hardware and practical performance.
6. Promotional icon shows the hammer mid-strike and one cog-shell egg; thumbnail shows hero carrying the brass heron away from the lantern-backed guardian.

The slice exercises the same **quality bar and information flow** while keeping its creative content original.

## 5. Claims that need live verification

- Exact current zone roster, prices, rarity odds, pickaxe break values, mutation multipliers and event schedules.
- Exact UI layout on mobile, current icon rotation and experience thumbnails.
- Mesh topology, texture resolutions, rig setup, lighting settings, server code and measured conversion or retention.
- Whether reported changes between 2026-09-30 and 2026-10-09 reflect renaming, an update or distinct versions. The dated screenshot guide explicitly notes the Hell/Volcano ambiguity. [Zone screenshot collection](https://breakstealegg.wiki/zones/).
