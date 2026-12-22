# Start here

Production playbook for original Plunium games in the style of Roblox's viral collect-and-steal simulators. The case studies use **Steal An Egg** by and Collect Rare Pets (place 107778070777162) and **Break and Steal an Egg** by ILGames x Eggs (place 114326934417838). Historical footage and screenshots describe specific builds. Original Plunium recipes and prototype numbers are marked as design proposals. [Steal An Egg on Roblox](https://www.roblox.com/games/107778070777162/Steal-An-Egg) · [Break and Steal an Egg on Roblox](https://www.roblox.com/games/114326934417838/Break-and-Steal-an-Egg)

## Plunium house style (read this first)

Every Plunium game uses the look approved in Steal A Character!:

- **Screens, menus, buttons and HUD:** [[Plunium screen UI style]]
- **Maps, props, eggs and machines:** [[Plunium building style]]
- **Guards, pets and bosses:** [[Studded creature style bible]]

Where another note describes a different look, these three win. The studies of other games are for layout, behaviour and ideas.

## Building a whole playable slice with Claude?

Start with the [one-shot build brief](Gameplay%20Systems%20and%20Testing/10%20-%20One-shot%20build%20brief.md). Use the [blind benchmark and scorecard](Gameplay%20Systems%20and%20Testing/11%20-%20Blind%20benchmark%20and%20scorecard.md) to score the result from Studio evidence. For a single asset, choose its folder below.

## Modelling a creature, guard or prop?

Start with the [[Studded creature style bible]]: the owner's own video references, with colours, stud size, proportions and a score sheet. Build it with the [[Studded creature build pipeline]], which includes the tested way to get paint and studs on the same mesh.

## Promotional art

For promotional art, start with [[Measured icon art direction from three games]] and [[Measured wide thumbnail composition and hierarchy]]. Follow [[Render game assets for discovery art]], [[Discovery art defect checklist]] and [[Thumbnail proof sheet and release review]] to produce and verify an original render. For the current handmade look and next Studio shot, use the Plunium style gate in [[Thumbnail storyboard and render workflow]].

## Deep production breakdowns

| Task                  | Reference analysis                                    | Build and verify                                                                                                         |
| --------------------- | ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Zone blockout         | [[Plunium building style]], [[Zone frame measurements and composition]] | [[Modular zone kit and Studio assembly]], [[Lighting, materials and zone diagnosis]], [[Original Nuclear kit prototype]] |
| HUD and menus         | [[Plunium screen UI style]], [[Measured HUD and menu anatomy]] | [[Roblox UI components and responsive layout]], [[UI transitions and interaction specifications]]                        |
| Character or pet      | [[Model decomposition from gameplay frames]]          | [[Blender to Studio asset pipeline]]                                                                                     |
| Eggs and guards       | [[Egg geometry, readable tiers and break parts]]      | [[Guardian modelling and telegraph tests]]                                                                               |
| Pens and machines     | [[Plot construction, walking rigs and label density]] | [[Machine and tool construction from references]]                                                                        |
| Playable quality pass | [[Original Nuclear kit prototype]]                    | [[Studio quality review for the vertical slice]]                                                                         |

## Choose the folder for your task

| Folder                       | Inspect the reference                             | Build                                        | Continue with                                  |
| ---------------------------- | ------------------------------------------------- | -------------------------------------------- | ---------------------------------------------- |
| Game Icons                   | [[Icon reference studies]]                        | [[Square icon art direction and review]]     | [[Icon briefs for Steal a Character]]          |
| Thumbnails                   | [[Thumbnail reference studies]]                   | [[Thumbnail storyboard and render workflow]] | [[Thumbnail comparison and iteration sheet]]   |
| UI and UX                    | [[UI reference studies and screen anatomy]]       | [[HUD and menu implementation]]              | [[HUD icons, labels and accessibility review]] |
| Eggs and Hatching            | [[Egg reference studies]]                         | [[Egg modelling, hatching and 2D exports]]   | [[Hatch and reward effects]]                   |
| Characters and Pets          | [[Creature and character reference studies]]      | [[Model sheets, 3D clothing and rig checks]] | [[Pen and base reference studies]]             |
| Zones and Maps               | [[Zone composition comparison]], [[Player-view zone evidence and SAC quality brief]] | [[Zone kit and Nuclear worked brief]]        | [[Steal An Egg world and hub references]]      |
| Guards and Chases            | [[Guardian reference studies]]                    | [[Guard pursuit tuning and playtest]]        | [[Carry and banking state design]]             |
| Bases and Pens               | [[Pen and base reference studies]]                | [[Walking pens and upgrade tiers]]           | [[Economy and pacing worksheet]]               |
| Tools and Machines           | [[Treadmill, pickaxe and incubator references]]   | [[Machine blockouts and upgrade ladder]]     | [[Shop and event reference studies]]           |
| Effects Animation and Audio  | [[Effects and feedback reference studies]]        | [[Hatch and reward effects]]                 | [[Egg modelling, hatching and 2D exports]]     |
| Progression and Economy      | [[Progression reference studies]]                 | [[Economy and pacing worksheet]]             | [[HUD and menu implementation]]                |
| Monetisation and Live Ops    | [[Shop and event reference studies]]              | [[Designing shops and update events]]        | [[Progression reference studies]]              |
| Gameplay Systems and Testing | [[Gameplay reference studies]]                    | [[Carry and banking state design]]           | [[Claude build handoff and review]]            |
| Reference Library            | [[01 - Evidence and annotated visual references]] | [[04 - Footage audit and screen inventory]]  | [[05 - Visual benchmark and asset recipes]]    |

## Steal a Character zone redesigns

**Done:** all of these zones were rebuilt in December 2026 in the [[Plunium building style]]. The briefs are kept as history and as examples of how to write one: [[Volcano — zone redesign brief]], [[Candy — zone redesign brief]], [[Jungle — zone redesign brief]], [[Cyber — zone redesign brief]] and [[Heaven — zone redesign brief]]. Each has three image references, a one-line feeling, the current-version failure to check in Studio, and specific landmark, path and prop requirements. The notes do not claim a live Studio inspection; capture the existing zone before making a final removal list.

## Use the notes during production

1. Open the reference study for your task. Use the embedded frame or source link to compare visible shape, scale, placement and lighting. Check the title and place ID before using a similar-title image.
2. Open the build note and inspect the actual Plunium scene or source files. Record the camera, relevant existing assets and the gameplay state at issue.
3. Build one original piece through its normal Roblox entry point. Follow the render or Studio checks in the note. Use [[Claude build handoff and review]] to document the screenshots, test outcomes and corrections.
4. Refer to [[02 - Comparative reverse engineering]] for gameplay differences and [[08 - Nine-zone visual atlas]] for the full dated Break screenshot set.

### Source coverage

The visual case studies draw from inspected public icon, thumbnail and gameplay images. The timestamped action studies use published footage descriptions. This research does not establish current asset lists, proprietary production methods, exact model dimensions, or measured game performance. Test the production recipes inside your own project.
