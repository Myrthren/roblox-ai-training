# Visual benchmark — icons, thumbnails, eggs and collectible assets

Use this with [[01 - Evidence and annotated visual references]]. The images below are external references. Every creative brief asks for original Plunium designs. Do not copy another game's characters, shell patterns or promotional art.

## 1. Discovery art

### Break and Steal an Egg icon — one-frame action

![Break and Steal an Egg icon](https://tr.rbxcdn.com/180DAY-d6f54810d192970eba988bd23a5c235a/512/512/Image/Png/noFilter)

[Full image and attribution](https://robipedia.com/game/break-and-steal-an-egg-10765288803). **Observation:** figure with raised cool-blue pickaxe, oversized multicolour egg, nest, bright grass and a sleepy white creature. The egg and tool are separate high-contrast colour masses. Body gesture indicates the next frame will be impact. The large prop serves as both target and implied prize. **Inference:** a square card sells the primary verb without a written description. The sleeping character adds a second, comic story beat and a hint of risk.

**Rebuild method:** place a novel hero on one third of a square, a new reward object in the other two thirds, and a single readable tool diagonal between them. Limit the background to two depth layers plus sky. Make the hero face visible. Render a flat silhouette pass first; reject any draft where the tool merges with the face or the egg merges with the torso. Make a second material pass with coherent shadow direction and a controlled accent glow. Resize to small discovery-card scale and ask someone to identify the action in two seconds.

### Break and Steal an Egg thumbnail — reward cluster and guardian

![Break and Steal an Egg thumbnail](https://images.robipedia.com/screenshots/10765288803/0.png)

[Full image and attribution](https://robipedia.com/game/break-and-steal-an-egg-10765288803). **Observation:** pickaxe wielder foreground-left; several warm, luminous eggs in the right foreground; very large white creature behind them; simple green stepped terrain and blue sky. The cool weapon contrasts with warm egg material. Overlap orders the planes as player → eggs → creature → landscape. **Inference:** multiplication of the same object signals abundance, while the creature introduces looming danger.

**Rebuild method:** storyboard six thumbnail cells, each with one readable action and one clearly themed biome. Keep foreground collectible count small and choose purposeful value contrast. Give the guardian anatomy specific to the new biome. Crop to a narrow card and test it alongside other Roblox game tiles. Reject an image that depends on tiny lettering or background VFX to explain itself.

### Steal An Egg historical promotional example — chase and prize

![Steal An Egg historical icy thumbnail](https://tr.rbxcdn.com/180DAY-3a7682bf777c8b5a9ee044f2ff932ae6/768/432/Image/Webp/noFilter)

[Primary experience and creator](https://www.roblox.com/games/107778070777162/Steal-An-Egg) · [media history](https://rivalducks.com/apps/radar/games/10563114921-steal-an-egg). The image was indexed under this place but its exact campaign date is unconfirmed. **Observation:** runner carrying a bright egg, enormous white pursuer, icy crystals and a contrasting nest. The avatar and egg form the first read; pursuer and directional gesture provide the chase story. **Production lesson:** the image presents player, reward and danger at distinct sizes. For a new game, use a fresh environment and original figures and write only the reward cue that changes the viewer's decision.

### Current-media audit

The primary *Steal An Egg* icon was updated many times in 2026. The [tracked icon history](https://rivalducks.com/apps/radar/games/10563114921-steal-an-egg) and [official listing](https://www.roblox.com/games/107778070777162/Steal-An-Egg) should be revisited on a specific production date. Compare campaign changes in hero pose, environment, creature emphasis and text placement. A historical image cannot establish the current creative direction. Record each selected icon URL and date in the implementation ticket.

## 2. Egg asset construction from observed in-game roles

The two games give eggs different roles. In *Steal An Egg* the egg is a carried object and an incubating investment. In *Break and Steal an Egg* the world egg is also a destructible target that releases a creature. The [official game pages](https://www.roblox.com/games/107778070777162/Steal-An-Egg) and [Break gameplay audit](https://playsurge.gg/breakdowns/break-and-steal-an-egg) establish these functions.

**Asset contract for an original egg family:**

| Layer | Questions Claude must answer | Deliverable |
| --- | --- | --- |
| Distant read | Is it recognizable as an egg from player camera? Does it differ from neighbouring shells without labels? | 64 px silhouette sheet, normal camera capture |
| Geometry | What is the base mass, crown, seam, attached motif and foot contact? | Front/side/three-quarter views, collision and pivot |
| Surface | Which marks are raised geometry, material blocks or texture? How does lighting respond? | Material swatch, day/night capture |
| Interaction | Is it grabbed, hit, grown, hatched or displayed? | Carried/impact/incubation/open states |
| Value | What communicates tier without obscuring pattern? | Rarity outline or local VFX plus legible label |
| Sound/motion | What sound fits material? How does it react on first and last strike? | Impact, shake, crack and reveal clips |
| Performance | Can ten or more appear at once? | Multi-instance frame and memory check |

**Worked original example:** A marsh-gear egg uses moss-green shell, broad brass ring and protruding clockwork tooth crown. From 20–30 avatar lengths away, the ring and crown remain visible; on strike, a segmented gear seam lights briefly and advances through authored cracks. On hatch, the crown parts and the animal rises. This is a proposed prototype, not a reference-game asset. Build a common, rare and exceptional shell with different geometry and highlight treatment. Keep the same world motif across their nests.

**Failure diagnosis:** If the shell reads as a sphere, narrow the top and widen the lower third. If variations differ only by colour, change silhouette or attachment. If hit VFX hides progress, reduce particles and reveal more exposed crack geometry. If a carried egg clips the player, retest grip offset against animation and high movement speed.

## 3. Collectible creature construction

![Steal An Egg pen screenshot](https://files.bo3.gg/uploads/image/129278/image/webp-d456cb4a1beeb999c5591b272c0282da.webp)

[Full screenshot and guide](https://bo3.gg/games/articles/steal-an-egg-pets-guide). **Observation:** large recognisable pet silhouettes stand in a green pen, with player and HUD providing scale. The payoff is visible in the world. **Inference:** the highest-value pieces have enough volume and distinguishing shape to catch attention beyond the owner's plot.

**Design process for Claude:**

1. Draw eight black silhouettes at a consistent apparent distance. Include at least four body plans: low quadruped, tall biped, broad creature and suspended or winged form. Do not simply swap horns and colours on one base mesh.
2. Select one and annotate head mass, spine line, joint placement, facial focal area and a single signature feature. Front and side must have believable consistent proportions.
3. Build an untextured blockout in Studio or Blender next to the avatar and inside the eventual pen cell. Check front, side, rear, three-quarter and overhead gameplay view. Correct anatomy now.
4. Add major geometry before small markings. Set hard/soft edges intentionally. Distinguish eyes from highlights. Keep all defining features attached and visibly connected.
5. Establish material groups for skin/fur/metal/stone, then choose one accent. Test lit and shadowed views before emissive VFX.
6. Rig a small neutral idle, locomotion or hover, pick-up pose and hatch reveal. A pet should never slide through its footprint or intersect a fence during a loop.
7. For size variants, scale from a defined root and adjust pen spacing, hitboxes, shadows, floating labels and camera framing. For mutations, preserve the base creature's silhouette and add a controlled layer.
8. Populate an entire pen with different pets, repeats and maximum sizes. Review visual clutter and client performance at that density.

**Specific defects to reject:** body parts at inconsistent scales, flat clothing pasted over intended 3D garment, floating accessories, eyes misaligned between front and side, saturated emission flattening the model, repeated idle timing making every pet move in lockstep. Reject “looks roughly similar” as a completed reference match.

## 4. Naming and evidence

Name each reference file in the production ticket using creator, place ID, media date and subject. Attach a side-by-side comparison of reference and new asset. For each mismatch, describe the observable issue and the correction, such as “guardian fills only half the vertical frame; enlarge torso and lower camera.” Do not claim exact mesh topology or Roblox lighting values from a compressed external image.
