# Plunium building style

**This is the approved look for every Plunium map, prop, machine and egg.** All the zones, guards, pens and eggs in Steal A Character! were rebuilt this way in December 2026. When another building note in this vault gives a different look, this page wins. For creatures, also read [[Studded creature style bible]]. For screens, use [[Plunium screen UI style]].

![Six zones](Plunium%20style%20references/Six%20zones%20in%20game.jpg)

## The look in one paragraph

Chunky toy shapes with big flat facets. Every object is a few heavy masses plus a handful of medium details. Light and shadow are **painted into the vertex colours**: dark in creases and at the root, bright on top and at the tips. A small, even grid of Roblox studs covers matte surfaces. Studs are the surface, never the shape. One glowing accent per object, placed on purpose. Strong, saturated colours with coloured shadows, never grey ones.

## Ten rules

1. **Silhouette first.** It must read filled in solid black at 96 px.
2. **Exaggerate one mass** until it feels slightly too big.
3. **Three sizes of shape:** 1–5 large, 5–20 medium, a few small groups.
4. **No untouched boxes, balls or cylinders.** Cut corners, taper, tilt a few degrees, vary sizes by 5–15%.
5. **Pieces overlap** and sink into each other. No gaps, nothing floating, nothing paper-thin.
6. **Four colours per material:** crease, main, light, highlight. The hue shifts as it gets lighter.
7. **Studs on matte surfaces** (rock, bark, snow, cloth). Metal, glass, gems and icing are smooth or glossy.
8. **Studs stay one size** across the whole object. Do not model bumps or LEGO bricks.
9. **Glow on 5–15%** of the surface, one colour family, brighter in the middle.
10. **Look at it** in Blender, then in Studio beside the reference, then in play at eye height.

## Material colours

| Material | Crease | Main | Light | Highlight |
| --- | --- | --- | --- | --- |
| Leaf | `#0E5030` | `#1F8A40` | `#4CC04A` | `#A8EC62` |
| Bark | `#3A1C12` | `#6E3C20` | `#A0683A` | `#D4A066` |
| Red rock | `#3E1E34` | `#743A50` | `#A85C68` | `#D6908A` |
| Stone | `#4A5068` | `#828AA0` | `#B8C0CE` | `#EAF0F6` |
| Snow | `#7C9CD8` | `#BCD2F6` | `#ECF5FF` | `#FFFFFF` |
| Ice | `#2C86E0` | `#64C4FC` | `#B4ECFF` | `#FFFFFF` |
| Gold | `#7C3C00` | `#D88404` | `#FFB81C` | `#FFE67C` |
| "Black" | `#08080E` | `#181A24` | `#2E3242` | `#585E74` |

Glow is a core `#FFE890` with an edge `#FFB020`. Main colour covers about 60% of an object, a clearly different second colour 25–30%, accent and glow the rest. Neighbouring areas change ground, wall, plant and accent colour together.

## How to build an area

![Landmarks and hub](Plunium%20style%20references/Landmarks%20and%20hub%20in%20game.jpg)

- **One idea per area, shown everywhere.** Candy means icing on the walls, cane lamps and gumdrop bushes.
- **Keep the walkable middle empty.** Detail sits at the foot of the walls, in corners and at gates.
- **Walls** are 2–3 layers of big blocks, each set back a little, with a cap (turf, snow, icing) that hangs over in uneven tongues. Fallen blocks and bushes hide the join with the floor.
- **Path borders:** alternating blocks in two colours. They help more than any prop.
- **One landmark** 2–4 times taller than the rest, visible from the entrance.
- **Second row** behind the walls: trees, then hills. It hides the edge of the world.
- **Props in threes** (big, medium, small) with space between groups. Turn and scale each copy. Place them on purpose, never by random scatter.
- **Module list** for 300–400 studs: 3 wall variants, 1 path edge, 1 landmark, 1 gate, 2–3 trees, 2 rocks, 2 plants, 1 lamp, 2–3 story props, 1 backdrop.
- **Sizes in studs:** lamp 10–12, bush 3–5, tree 22–32, cliff 22–30, landmark 45–120, path 24–30 wide. A player is about 5 tall.

## Eggs, machines and guards

![Eggs and a machine](Plunium%20style%20references/Eggs%20and%20machine%20in%20game.jpg)

- **Eggs** keep one readable egg body. The theme comes from a crown, horns, wings or a big emblem that breaks the outline, plus one glow.
- **Machines** need one exaggerated part (a spoiler, a turbine, a hammer) and the same studded base with alternating border blocks.
- **Guards** use a big head and paws, an angry brow, small bright eyes and a coat of thick overlapping shards.

![Guard](Plunium%20style%20references/Guard%20in%20game.jpg)

## Studio settings

| Setting | Value |
| --- | --- |
| Studs | A `MaterialVariant` on Plastic. ColorMap `rbxassetid://10509831729`, NormalMap `rbxassetid://10509831753` |
| Stud size | `StudsPerTile` 1 for scenery. For creatures and held items use height ÷ 40 |
| Painted meshes | `TextureID` empty, no `SurfaceAppearance`, part colour white. A texture hides the studs |
| Neon parts | Tint the part colour, or they turn plain white |
| Lighting | Brightness 3, clock 13:36, latitude 45, shadow softness 0.45, exposure 0, style Soft |
| Ambient | `#80808C`, outdoor `#9696A8`, diffuse 1, specular 0.4 |
| Colour correction | Contrast 0.2, saturation 0.1 |
| Atmosphere | Density 0.31, haze 0, glare 0. Little or no bloom |
| Meshes | Anchored, no collision, touch or query. Simple invisible blocks do the colliding |
| Triangles | Prop 100–600, tree 170–700, wall 1,000–2,500, landmark 5,000–12,000, under 250,000 in view on phones |

## Work order

1. Collect 3–6 references and note masses, outline, colours, glow and size beside a player.
2. Write one sentence per object: thing, material, job. "A market stall made of gingerbread."
3. Build **one hero object and one small prop**. Show them in Studio at player height and get the owner's yes.
4. Build the rest as a kit in one Blender script per area. Fix shapes there, not in Studio.
5. Export, place, then check from eye height and in play.

## Mistakes already made

| Looks wrong | Cause |
| --- | --- |
| "Stud slop" | The shapes are plain boxes. Adding or removing studs changes nothing |
| LEGO | Studs were modelled. Use the stud material |
| Everything looks the same | Same size, spacing and angle. Break one of the three |
| Good from above, dull in play | It was only checked from a flying camera |
| Model is black in Studio | Colours were exported as linear instead of sRGB |

## Making it fit another game

Keep the rules, settings and budgets. Choose these on purpose and write them down first: three theme words, one colour row per material, one signature shape repeated everywhere, and how round or sharp the shapes are. Do not copy Steal A Character!'s zones.

**Working kit:** the full guide with the tested Blender kit and the Roblox installer is `Building Style Guide.txt` in the Steal A Character! project folder on the owner's PC. It is not stored in this public vault. The method is also described in [[Studded creature build pipeline]].
