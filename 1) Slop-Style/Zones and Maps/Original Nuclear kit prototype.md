# Original Nuclear kit prototype

> This is an early greybox. For the approved shapes and colours, use [[Plunium building style]].

This original blockout translates observed staging from the Break zone frames into a Steal a Character setting. It uses dark neutral surfaces, a clear route, offset prize bays and a compact guard silhouette. Cooling towers identify the destination. All dimensions are prototype units. The screenshot analysis is in [[Zone frame measurements and composition]].

![Approach and skyline](Nuclear%20blockout.jpg)

![Encounter camera beyond the checkpoint](Nuclear%20encounter.jpg)

## What the two cameras show

The approach frame checks landmark scale and lane entry. The full cooling tower crowns hold the skyline. The checkpoint still occludes part of the guard from this angle, so a player sees the location before seeing the encounter. The inside frame checks shell silhouettes and guardian readability and demonstrates why each camera needs its own inspection. For a real approach, use a standing gameplay camera to confirm that the intended first prize stays visible under the beam throughout entry.

| Asset | Dimensions or location in the script | What to replace at production quality |
| --- | --- | --- |
| Floor and route | 30 × 52 floor, 12 between painted boundaries | Grid-aligned kit, tested collision, authored material and subtle scale pattern |
| Checkpoint | 17.5-wide span with piers at x ±8.1 | Original warning motif, edge identity and boundary trigger |
| Towers | Heights 17 and 19, separated in depth | Cooling-tower profile, visible seams and service structures |
| Plinths and shells | Three off-axis positions, shell top at 3.12 | Distinct shell tiers, tier-aware staging, sockets and complete interactable states |
| Guard | 5.9-wide chest and a recessed-looking status strip | Original silhouette, rig, foot placement and authored warning sequence |
| Avatar marker | About 3.6 high | Actual Steal a Character rig and default movement camera |

## Reproduce the prototype

Run the included [Blender generator](build_nuclear_blockout.py) with Blender 4.3.2 or a compatible version. Use background mode. It creates an editable .blend with the approach camera and writes two PNG renders. It clears the default scene, so use it in a fresh Blender session.

```powershell
blender -b -P build_nuclear_blockout.py -- --out ./nuclear-study
```

The script ran successfully and produced both renders and a scene with 49 mesh objects. This demonstrates the kit's geometry and first-pass composition. Collision, animation, UI, live lighting and gameplay remain Studio checks. Use [[Modular zone kit and Studio assembly]] and [[Studio quality review for the vertical slice]] for those steps.
