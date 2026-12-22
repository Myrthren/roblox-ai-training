# Egg geometry, readable tiers and break parts

> **Look:** use [[Plunium building style]] for shapes, colours, studs and lighting. This page covers egg structure and break parts.

The **Galaxy** image shows dark stepped shells with a pale central star and separate warm fireball silhouettes. The luminous area does most of the rarity signalling. The **Hell** frame shows bright orange low shell bases below pale wings, and a darker angular shell with orange seam lines. These different eggs can share a stage footprint while remaining individually legible. [Galaxy image](https://breakstealegg.wiki/images/gameplay/zone-9.webp) · [Hell image](https://breakstealegg.wiki/images/gameplay/zone-7.webp)

## Model an original family

Use normalized shell height 1.0. For an egg-like mass, try profile radii around 0.19 at 0.00 h, 0.40 at 0.25 h, 0.37 at 0.58 h, 0.23 at 0.84 h, and near zero at the top. Round over the lower seating edge and inspect from the side. Use 12–20 sides as a blockout range. Add steps or a waist to distinguish later forms. Keep the mesh centred so carry, socket and inventory export can use the same source orientation.

| Example tier  | First read                                   | Model technique                                | Hit and reveal behaviour                                           |
| ------------- | -------------------------------------------- | ---------------------------------------------- | ------------------------------------------------------------------ |
| Ceramic pod   | Rounded gray shell and dark base flange      | Lathed profile, one inset panel                | Local star crack, shell shift, then plain debris                   |
| Shielded pod  | Side ribs and clear lens                     | Broad wrap panel, separate inset band and lens | Amber damage cue around lens. Fragments open away from the reward. |
| Reactor relic | Thick uneven upper crown and green core seam | Three offset crown plates and layered shell    | Settle briefly on break. Rim widens and gives room to reveal.      |

Use independent intact mesh, socket, grip, damage overlays and break pieces where practical. Give each piece a one- or two-hit physics substitute when far away. Author variants at the same pivot. Check that transparent fracture visuals do not hide the pickup prompt and particles leave the reward unobstructed. Keep range and camera view before changing shell scale. See [[Egg modelling, hatching and 2D exports]] and [[Hatch and reward effects]].

One original benchmark shell is built by the script in [[Original Nuclear kit prototype]]. The blockout band and plain cap are dedicated geometry. The model should develop a clearer family-specific crown and supporting staged break parts before approval.
