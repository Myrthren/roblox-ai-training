# Modular zone kit and Studio assembly

> **Look:** use [[Plunium building style]] for shapes, colours, studs and lighting. This page covers the grid, pivots and build order.

## Establish the module grid

Measure the real avatar height **H** and width **W** in the target build. Measure walkable width from collision boundaries and length from the entry plane to the last usable target. Start an original corridor study with a main route 5–7 W wide. Keep the nearest target just off its centre. Allow room to move around another player at the entrance. Size a starter target about 0.45–0.75 H and place target and guard in different screen regions as you approach. Increase the guard and landmark in stages while checking projected size. The values are Plunium blockout ranges. Compare against measured frames in [[Zone frame measurements and composition]].

| Module | Pivot and assembly | Surface treatment | Verification |
| --- | --- | --- | --- |
| Floor bay | Bottom-grid corner or centre pivot consistent across all modules. Use straight rectangular proxy collision. | Use small repeating surface pattern at close range. Large floor colour fields define walk lanes. | Floor seams hold no movement step. Repeating pattern stays quiet while running. |
| Retaining wall, corner and cap | Align endpoints to the floor grid. Wall at same thickness and cap height at joints. | Use one mass and one trim. Introduce silhouette variation at corners. | No visible gaps from below or along the corridor. |
| Entrance arch, rails and frame | Pivot at threshold and orient along travel direction. Separate boundary trigger from artwork. | Use a strong shape and local accent. | Entry sign, first prize and path identifiable at intended speed. |
| Stage and nest | Pivot on floor beneath the prize, with a dedicated model socket. | Broad material contrast at the shell base. | No hovering or wobble at minimum and maximum egg sizes. |
| Landmark, guard and props | Landmark on an off-route anchor. Guard spawn and return anchors separate. Props grouped as foreground/midground/distant. | Let large contextual objects stay quieter than reward accents. | Check pursuit from two target depths with player and guard body boxes visible. |

## Studio sequence

1. Make a reusable kit model and a disposable graybox. Align pivots, lane and collisions first. Walk at early and late Speed. Check edge rails and corner transitions with the live controller.
2. Add entrance, safety boundary, target sockets, guard anchors and return line. Validate visibility with the gameplay camera locked to three repeatable positions.
3. Add landmark and 2–3 medium-scale prop clusters. Give the nearest and farthest target distinct background values. Inspect screenshot in grayscale, then choose palette.
4. Apply materials by role: ground, structure, target, threat and accent. Use the stud `MaterialVariant` for studs. Do not model them or use a decal. Use texture or material repetition in large areas. Profile before using individual instances per stud.
5. Add the sound and VFX pass after the route and focal points work. Test concurrent effects, then check whether any gameplay cue depends on graphics quality. Profile many active guards and full plots together. [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/design)

During a redesign, keep the active scene available as a comparison and exercise interactions through the normal game entry. Record before and after screenshots at identical transforms. Capture approach, guard view, deepest target and safe return. Flag geometry that only looks good in freecam. See [[Original Nuclear kit prototype]] for a runnable blockout.
