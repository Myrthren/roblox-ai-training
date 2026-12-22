# Lighting, materials and zone diagnosis

> **Live values:** the lighting and stud settings that work with our painted models are in [[Plunium building style]]. The Nuclear palette below is an early proposal.

## Reconstruct the effect visible on screen

The Hell screenshot has cool dark ground, dark angular silhouettes and warm transparent-looking seams along rock fins. The Galaxy frame uses a darker environment and small highly bright regions of shell or halo. A very bright core with a still-visible background edge is a better target than globally increasing Bloom. Candy puts the brightest hues into large surfaces, then gets useful contrast from a green guard against pink. These are observations of output. The lighting engine and source materials are unknown. [Dated zone frames](https://breakstealegg.wiki/zones/)

| Surface role | Nuclear palette starting point | Studio decisions |
| --- | --- | --- |
| Route floor | Slate gray #434B57 | Pattern with shallow value difference. Make edges visible and reinforce geometry at real intersections. |
| Large structures | Cold concrete #737E86 | Use three major values. Let towers remain recognizable when graphic detail is hidden. |
| Moving and load-bearing metal | Navy-black #232C34 | Chamfer broad edges in mesh and use different roughness from concrete. Follow structural joins. |
| Guidance | Amber #F6A722 | Keep rails and route markers distinct from the attachment socket and reward. |
| Active core | Acid green #B3F653 | Concentrate around a seam, lens or active state. Give labels a high-contrast edge or background. |

Codes are original palette choices. Evaluate in the live lighting setup. Capture dark, bright and intermediate device quality. Separate perceived lighting from unit conversion. Tune exposure and ambient contrast with VFX invisible, then add local emission and light cues. Avoid globally shifting colour to fix a single prop. [Roblox lighting and effects](https://create.roblox.com/docs/environment/lighting)

## Recover a failed scene

- **Generic industrial theme.** Hide the props. If the skyline reads as anonymous boxes, model cooling-tower waists, checkpoint proportions and a strong plant silhouette before adding pipes and signs.
- **Detail only in close-up.** Swap tiny functional decor for medium-scale groups and select two visible joints to show the construction. Keep the route clear.
- **Bright target disappears.** Check value behind the silhouette at all three normal camera depths. Move it in front of a quieter plane. Lower the halo around the outer contour, then brighten the core.
- **Guard blends into backdrop.** Use a dark shape against clear sky or light edge at its legs or face. Stage the guard and reward independently.
- **Map looks flat from spawn.** Add one foreground frame, a midground prize stage and an identifiable distant skyline. Project the plan into player eye height. Preserve the width of the actual route.

Judge screenshots with the avatar grounded and the target controls reachable. Capture a lit and an effects-disabled frame at the same camera. Record exact geometry and material changes that corrected each issue.
