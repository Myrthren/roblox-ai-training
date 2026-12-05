# Thumbnail storyboard and render workflow

For measured reference compositions and true-size asset checks, see [[Measured wide thumbnail composition and hierarchy]], [[Render game assets for discovery art]] and [[Thumbnail proof sheet and release review]].


Create a separate storyboard for **the pursuit**, **the collectible reveal**, and **the biome fantasy**. See [[Thumbnail reference studies]] for the difference between an imminent strike and a pose that already shows possession. Render only a premise the game can demonstrate in play.

| Panel | Original Steal a Character composition | What to test |
| --- | --- | --- |
| Pursuit | Camera low, carrier crossing right, character slung at readable angle, oversized guard entering from left, escape sign beyond carrier | Face, carried model and guard visible with labels hidden |
| Reveal | Carrier pushes aside a token case, character stands on a lit platform, coloured rim light defines distinct custom clothing | At feed width the viewer can identify character silhouette and source |
| Zone | Foreground character, middle ground route, original guardian framed by far landmark | Looks like a playable space and communicates the zone's unique theme |

Use 16:9. Work at 1920 × 1080 and export a 320 × 180 proof. For an art-directed frame start with a mild 35–50 mm equivalent perspective, then adjust distance until the nearest limbs stop ballooning. Put the object and action in the inner 80% of the frame. Use atmosphere behind the garden, castle or industrial backdrop so details in the front conquer the read. Keep three depth planes even in the flat grayscale preview. [Roblox thumbnail guidance](https://create.roblox.com/docs/production/publishing/thumbnails)

Submit the thumbnail with a single sentence describing the action and a matching screenshot of the actual feature. Review the face, hands, feet, shadow and carried rig at full size. At feed size, remove any words whose only effect is to fill empty sky. If testing two assets, change one major idea at a time and compare performance on the same surface and time window. Track clicks and evidence that the depicted action matches what players find after joining.

## Plunium style gate: generated Roblox discovery art

**Current direction from the user:** produce the final icon or thumbnail through AI image generation, or AI generation mixed with Blender modelling/rendering. The earlier Studio-only *Crown Getaway*, *Crystal Close Call* and *Magma Breakaway* shots are rejected as final style examples. Do not ask the user to pick a favourite from that batch. Raw Studio captures may supply character identity, mechanics and environment facts, and Blender may supply controlled geometry and posing.

The intended finish should look deliberately art-directed and game-like rather than visibly synthetic: clean blocky anatomy, recognisable actual character design, a convincing supported carry, crisp edges, consistent perspective and simple coherent shadows. Use studs and toy-like material cues where useful. Reject melted accessories, inflated hands, extra joints, waxy/plastic faces, arbitrary bloom and floating feet. No amount of post-processing fixes a malformed pose.

### First generated brief: Crystal escape

- Read the actual `ThumbnailPlayerRig`, Frost Warden and Ibex references from the target place. Record the face, outfit, head and limb ratios, identifying armour and the zone's structural shapes. Use gameplay captures as references, not as the finished thumbnail.
- Write a composition prompt: Ibex enters from left, runner moves right with open escape space, Frost Warden is visibly supported by both hands, and the three silhouettes do not merge. Specify a low three-quarter view, clean daytime light, toy-like Roblox geometry and a coherent ground plane.
- Generate several controlled variants with the same action. If grip or anatomy repeatedly fails, pose the real or a faithful Blender model and use its render, mask or depth as guidance for AI editing. Preserve recognizable source identity in the final result.
- Review full-size face, hands, feet and carried character, plus the 320 × 180 proof. Reject any distorted or generic substitute. Correct the failing composition or model guide and regenerate. Keep the prompt, selected image, rejected examples and the reason for selection.
- Get feedback on this single widescreen proof before making a square composition or more variants. Until then, label the shot **proposed**, not approved.

**Evidence check:** verify the exact place and reference assets before asserting that the generated shot depicts in-game characters. If Studio access is missing, use provided reference sheets and label what could not be verified. Do not claim that a generated image is a raw Studio frame or that an untested mechanic works.
