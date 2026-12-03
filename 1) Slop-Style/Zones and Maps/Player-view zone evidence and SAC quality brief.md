# Player-view zone evidence and Steal a Character quality brief

Reviewed 3 December 2026 from four user-supplied Roblox screenshots and three short user-supplied clips. The source games and exact in-game measurements have not been verified. The screenshots and clips were supplied in the conversation and are stored in the `Player-view references/` folder. The observations below describe visible features; the recommendations are original design decisions for Plunium.

## Four screenshot studies

![Stone approach](Player-view%20references/Stone%20approach.jpeg)
![Crystal gateway](Player-view%20references/Crystal%20gateway.jpeg)
![Lightning arena](Player-view%20references/Lightning%20arena.jpeg)
![Ice basin](Player-view%20references/Ice%20basin.jpeg)

| Frame | What is visible | Design lesson |
| --- | --- | --- |
| [Stone approach](Player-view%20references/Stone%20approach.jpeg) | Large blue-gray stepped walls, green studded ground, thin winding dirt trail, one torch and a recessed stepped pyramid. The avatar is tiny at this camera distance. | The pyramid gives the scene a recognizable destination, but the broad empty foreground and uniform wall need a richer midground encounter. Add a clear collectible stage, guard silhouette, clustered props and an exit cue at the player's actual camera height. |
| [Crystal gateway](Player-view%20references/Crystal%20gateway.jpeg) | Large segmented luminous circular entrance with a central emblem, an asymmetric glowing crescent, waterfall, timber bridge and lanterns, mushroom towers, neon path boundary and mountain layers. | Foreground route, midground objective and distant skyline have different jobs. Repeating a limited set of motifs connects floor, gateway and props. Test with particles and bloom hidden to confirm the actual geometry and route still read. |
| [Lightning arena](Player-view%20references/Lightning%20arena.jpeg) | Broad gray studded floor, stacked rock walls, bright blue cracks, dead trees and a distant glowing orb on a stepped pedestal. | A repeated ground cue and distant objective establish theme. The small avatar and empty central floor leave the encounter feeling unfinished. Put a distinct guard stage, reward silhouette and medium-scale rock groups on the approach. |
| [Ice basin](Player-view%20references/Ice%20basin.jpeg) | Broad blue basin with irregular white floes, layered frozen cliffs, waterfalls, pines, crystals, visible vapour and an enormous curved tusk above the route. | Terrain, creature anatomy and water combine into one memorable identity. Keep the carry route and safety edge readable beneath the large silhouette. Check a second frame without vapour or glow. |

The screenshots illustrate quality and construction principles. Preserve the existing Steal a Character corridor, safety boundary, collectible behaviour and carrying loop when redesigning its zones.

## What the clips add

The vault copies of the videos were compressed for practical Git syncing. The original uploads remain available in the conversation.


- The [roughly one-minute vertical live gameplay recording](Player-view%20references/Vertical%20live%20gameplay%20recording.mp4) moves through bright themed routes and includes a purple encounter area and reward presentation. At phone scale, its big colour regions and landmarks remain legible. The social-video overlay obscures part of the game, so it cannot establish exact dimensions.
- The [short saturated environment montage](Player-view%20references/Environment%20montage.mp4) shows starter-green and arid scenes. Compare changes in terrain, vegetation and skyline while preserving a simple path. Editing and compression make it unsuitable for sampling exact materials.
- The [construction and reveal montage](Player-view%20references/Construction%20and%20reveal%20montage.mp4) shows a Studio-like build shot, an item reveal and several environments. Its scenes may come from different builds. Use it to define separate build and reward proof frames, not a continuous map layout.

## The per-zone brief now required

1. **Identity:** Name one distinctive landform or landmark, a secondary silhouette and an original guard/reward motif. A palette alone is not enough.
2. **Plan and player views:** Record the existing footprint, entry, nearest and farthest rewards, guard anchors, safety edge and route. Capture entrance approach, encounter and pursued return using the normal gameplay camera and an avatar for scale.
3. **Three scale bands:** Define large skyline masses, medium prop/architecture groups and small materials/studs. Concentrate detail where players interact. Make distant detail quieter.
4. **Themed encounter:** Put guard and collectible in distinct sightlines. Check that the landmark frames the action without hiding the exit or reward.
5. **Material roles:** Assign ground, structure, danger, prize and path cue their own value and texture roles. Keep glow local. Compare effects-on and effects-off frames from the same camera.
6. **Reusable construction:** Document modules, pivots, collision and prop grouping. Measure avatar height and walkable width in the actual place before setting dimensions.
7. **Acceptance proof:** A player at spawn and while carrying must recognize the collectible, guard and route home. Check mobile view and both low and high relevant Speed. Compare unedited Studio screenshots with the desired composition and list actual discrepancies.

### Applying this to the existing zone notes

- The stone and lightning examples show why a clear skyline and ground theme still need a staged midground action. Use this when reviewing the Nuclear blockout and any zone with a large empty floor.
- The crystal and ice examples show richer depth, silhouette variation and motif repetition. Use these as quality benchmarks for individual SAC zone sheets, while keeping their props and layouts original to Plunium.
- [[Modular zone kit and Studio assembly]] supplies the grid and build order. [[Lighting, materials and zone diagnosis]] supplies the lighting checks. [[Zone frame measurements and composition]] shows how to measure a source image. Apply all three to each new per-zone sheet.
