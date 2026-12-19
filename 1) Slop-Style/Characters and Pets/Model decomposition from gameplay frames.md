# Model decomposition from gameplay frames

![Steal collection silhouettes](https://files.bo3.gg/uploads/image/129278/image/webp-d456cb4a1beeb999c5591b272c0282da.webp)

**Dinosaur.** The primary forms are a long horizontal skull, relatively short neck and compact body rising behind it. A red mouth cavity separates the two jaws, with repeated light triangles making the bite readable. Colour variations on the broad dark green planes read as secondary markings. Build jaw, teeth and face with a few strong forms before laying out surface patches. **Jellyfish.** The cap and dangling fringe dominate its outline. Its form stays identifiable through the crowded pen. A tall tentacle rhythm works because large neighbouring animals have wider, heavier bodies. [Pen screenshot and source](https://bo3.gg/games/articles/steal-an-egg-pets-guide)

![Break snowy foreground bird](https://breakstealegg.wiki/images/gameplay/zone-3.webp)

The bird has four high-level shapes: pale head, orange beak, blue body and red rear shape. Some fine parts vanish against white terrain, but the broad beak and blue torso still distinguish it. The small chicken in the Index has a clear cube head and contrasting bill and feet. Write silhouette from front, side and normal game view first. Eye placement then determines expression rather than species. [Snowy capture](https://breakstealegg.wiki/zones/) · [Index portrait](https://breakstealegg.wiki/images/gameplay/index-forest.webp)

## Geometry choices for an original character

| Contribution | Model it as | Check |
| --- | --- | --- |
| Silhouette and moving anatomy | Separate major masses, or a connected mesh with loops at the joint | Read body plan in flat colour. Run every supported pose. |
| Main face feature | Raised muzzle, eye housing, shaped mouth or visor matched to the face plane | Expressive from ¾ and clear at gameplay scale. |
| Layered armour or clothing | Visible thickness, seam and overlap physically attached to moving parts | Panel silhouette survives from side and rear. Elbows, collars and hips clear the pose. |
| Repeated decoration | Reusable geometry for broad features, texture for tiny marks | Avoid noisy small detail in a full pen. |
| Mutation treatment | One layer of new accent, surface response or original local VFX | Body, face and animation still read with bloom active. |

For a newly designed humanoid character, block out helmet, torso and major apparel first. Put the hero detail on a major silhouette edge and retain a quieter opposite side. Model the head from front and side in identical scale. Place irises and eyelids on the same face plane where appropriate, then check a ¾ render. For a carried pose, test the arc of arms, legs and accessories in motion. If hands float, fix constraints and attachment points first. See [[Blender to Studio asset pipeline]].

Newer and closer to the target look: [[Studded creature style bible]].
