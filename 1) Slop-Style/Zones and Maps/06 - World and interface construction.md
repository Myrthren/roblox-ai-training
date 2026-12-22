# World construction and interface — build from the player's view

> **Look:** use [[Plunium building style]] for shapes, colours, studs and lighting. This page covers layout and game states. For screens, use [[Plunium screen UI style]].

Read [[05 - Visual benchmark and asset recipes]] for eggs, pets and promotional art. This note explains how to assemble the game around those assets and how to check the result at normal play scale.

## 1. World layout extracted from the references

The recorded *Steal An Egg* session shows player plots around a flat Safe Zone and a long biome corridor with a timed egg reset. The recorded *Break and Steal an Egg* session shows a safe hub and successive zones with recommended Speed, egg clusters and guards. Both use the corridor to make later rewards visible and travel distance consequential. These observations come from [Steal footage audit](https://playsurge.gg/breakdowns/steal-an-egg), [Break footage audit](https://playsurge.gg/breakdowns/break-and-steal-an-egg) and [dated zone screenshots](https://breakstealegg.wiki/zones/).

### Original hub layout

Sketch the hub top-down before modelling. Put the player's plot entrance on an obvious path between spawn and the first zone. Keep treadmill, upgrade sign and income display visible from within the plot. The first egg should be discoverable without reading a tutorial. Place selling, fusion and trail or tool upgrades where a player returning from a run naturally passes them. Mark the protected boundary clearly in the world and in carry-state feedback.

A plot needs a coherent **display system**: aligned cells, accessible aisle, pen frame, grounded pet, earnings label and empty-cell treatment. At normal view, the most valuable creature should dominate; at close view, the earnings number and next action should be clear. Inspect maximum occupied plots, not only a starter plot.

![Base earnings screenshot](https://files.bo3.gg/uploads/image/129863/image/webp-66166c1c594cc089db25ed8a92b3a029.webp)

[Source screenshot](https://bo3.gg/games/articles/steal-an-egg-gamepasses-guide). The bright grid and fence give a simple placement order; floating money and offline income banner connect displayed eggs to earnings. For an original base, replace this exact look with deliberate plot architecture, stronger material hierarchy and player-specific visual progression.

### Zone kit specification

| Part | Purpose in the player's path | Evidence to capture |
| --- | --- | --- |
| Entrance marker | Name and recommended Speed before risk | Sign readable while running |
| Landmark | Recognise zone without HUD | Three-quarter screenshot from previous zone |
| Ground family | Distinguish biome and establish traversable route | Top-down and gameplay camera |
| Prop family | Build depth without obscuring eggs | Player-height comparison |
| Egg nests | Focus the expected interaction | From safe approach, close view and carry exit |
| Guardian | Advertise threat and theme | Idle, warning, chase and retreat |
| Exit line | Make successful return obvious | Screen during pursued escape |
| Transitional edge | Keep adjacent zones distinct and connected | View looking both directions |

**Build order:** graybox route and collision → entrance and destination visibility → landmark and guardian blockouts → egg and nest placement → broad materials/lighting → large props → small props → VFX/audio → distant/mobile review. The route and interaction should work before decorative polish. Reuse structural modules where it saves effort; alter skyline, guardian anatomy and egg motif so zones cannot be confused.

**Example original zone:** a flooded clocktower with shallow reflective channels, oxidised brass bridges and enormous rotating hands visible from the prior area. Three egg nests are mounted on distinct raised platforms. Guardian is a lantern-backed heron automaton with a brief alert pose before pursuit. The safe path has an obvious exit beacon. This example is a Plunium design brief, not an observed element of either reference game.

## 2. First-zone readability

![Break Forest starter screenshot](https://r2.bloxron.com/break-and-steal-an-egg/images/Break-and-Steal-an-Egg-beginner.webp?v=20261004-1)

[Source and date](https://bloxron.com/break-and-steal-an-egg/beginner-guide). **Visible:** starting tool, multiple eggs, direct “Break an Egg” cue, Shop/Index and Auto Swing, bright ground and simple trees. The first action is obvious and the environment remains open enough to see targets.

**Build instruction:** stand a new player at spawn with no tutorial text. They should see an egg or a path to it, a tool or pickup affordance, and a return destination. If they must rotate camera repeatedly to discover the first target, improve sightlines. Render text cues only where they clarify a step. Test against bushes, other players, floating rewards and phone controls. Record first-time player attempts and fix what they actually miss.

## 3. Interface state map

The dated [Steal gameplay screen audit](https://playsurge.gg/breakdowns/steal-an-egg) and [Break gameplay screen audit](https://playsurge.gg/breakdowns/break-and-steal-an-egg) show persistent resources and navigation alongside contextual carry, break, incubation and shop screens. Implement those as explicit UI states rather than a stack of unrelated ScreenGuis.

| State | Primary information | Primary action | Exit trigger |
| --- | --- | --- | --- |
| Spawn/hub | Income, Speed, currencies, upgrade and next destination | Train or set out | Enter zone / interact |
| Approach | Zone name, requirement, egg and guard | Choose target | Start break/take |
| Breaking | Target name, HP/crack progress, tool feedback | Hit or Auto Swing | Egg opens / interrupted |
| Reveal | Pet silhouette, rarity, weight, income, time to claim | Take or skip | Claim / despawn |
| Carrying | Item ownership, remaining time, escape direction and danger | Run or Drop | Bank / drop / expire |
| Incubation | Egg, timer, hatch readiness | Grow/hatch | Timer completes or action |
| Pen | Occupancy, earnings per slot and total, upgrade affordance | Place/equip/manage | Close plot view |
| Shop | Effect, price, owned/equipped/locked state | Buy/equip | Close |
| Index | Collection progress by zone, selected pet and claim state | Claim/select | Close |
| Event | Countdown, event effect and destination | Travel/participate | Event ends |

**Priority rule:** during carry or chase, the item and escape path outrank shop promos, chat badges and long floating income text. During an egg hit, HP and crack progress outrank an event timer. In a pen, earnings and pet identity outrank tool controls. Set a visual priority chart in the design file and enforce it per state.

### Worked HUD screen

- Approach: persistent Shop/Index as small icons, Speed and cash grouped in one compact area, zone sign in world, target interaction at egg.
- Hit: replace target interaction with crack progress close to the egg. Each accepted server hit updates crack mesh, sound and bar together; on rejection, reset prediction without lying about damage.
- Reveal: show the resulting creature unobstructed before the badge and particles appear. Give a readable choice and timer.
- Carry: reduce screen noise, reveal a danger colour and route cue, show Drop, keep Speed visible if it affects escape.
- Bank: short confirmation, pen insertion and income delta. Return HUD to hub state only after the server confirms ownership.

This is an original implementation design derived from the visible state changes, not a claim about the reference game's script architecture.

## 4. UI finish checks

Check on desktop and a narrow phone emulator at normal brightness. Capture all states and inspect the following:

- Text survives the environment behind it; outline weight remains consistent.
- Icons mean one thing across HUD, Index and shop; earnings, Speed and rarity have distinct treatments.
- Progress bars use progress direction and timing consistently.
- Floating labels have a maximum on-screen count or spatial clustering so a filled pen remains legible.
- Buttons can be reached while moving; carry Drop is separated from primary navigation to prevent accidents.
- Countdown displays change at a sensible frequency, retain units and do not jump backward after network corrections.
- Modal backgrounds reveal enough of the world to keep context without exposing hidden interactables.
- Shop purchase success, insufficient funds, duplicate ownership and disabled state each have a visible result.

## 5. Lighting and atmosphere

Use lighting to separate navigation layers: floor and route, interactable egg, guardian and distant landmark. Keep emissive features local so labels remain readable. Put contact shadow beneath every egg, nest and pet. Inspect the hub under day/night or weather shifts if the game supports them. The cinematic thumbnail can have dramatic contrast; gameplay must retain path and hazard clarity. Capture before and after screenshots at exactly the same camera transform to evaluate each lighting adjustment.

## 6. Studio handoff package

For each built zone, hand Claude or a reviewer a scene manifest containing entrance CFrame, target egg models, nest models, guardian rig and state animation IDs, safe-zone border, UI triggers, lighting settings, sounds, device screenshots and a short route video. Record asset ownership and where source files live. Attach observed reference URLs and list the original choices made for this zone. A scene is complete when a new player can find the egg, take or break it, react to pursuit and bank a reward, and when a full plot stays legible at the normal gameplay camera.
