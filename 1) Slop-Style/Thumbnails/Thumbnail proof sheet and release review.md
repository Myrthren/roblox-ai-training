# Thumbnail proof sheet and release review

The [proof-sheet utility](make_discovery_proof.py) accepts one square icon, one 16:9 thumbnail or both. Use it on Plunium-owned work. It renders native-pixel small colour and gray proofs, plus variant crops and a bottom-overlay stress test. It reads the inputs and writes a separate contact sheet. The crop and band represent internal checks, so compare final assets on the real Roblox surfaces too.

```powershell
python -m pip install Pillow
python make_discovery_proof.py --icon icon.png --thumbnail chase.png --out discovery-proof.png
```

| Proof | What to look for |
| --- | --- |
| Icon at 150, 96 and 64 px | Real face, collectible silhouette and clear action. Read all three at 100% zoom. |
| Thumbnail at 480 × 270, 320 × 180 and 160 × 90 | Leading focal point, direction and main reward. Keep the promise understandable without fine labels. |
| Grayscale | Key value edges remain around face, grip and prize. |
| Centre inset | Cropping 7% from every edge keeps face and grip safe. Stress the subject positions before changing actual framing. |
| Bottom overlay | A band over the lower 15% does not hide the only clue. Stress test, then inspect the real page placement. |

The utility was exercised on reference-sized files. These proofs measure readability for AI-generated art, Blender-assisted generation and renders alike. Use [[Discovery art defect checklist]] for anatomy, identity, geometry and shadow review. Compare color and value when text is off. Keep an editable source file with artwork, props and alternate overlays.

## Prepare the actual upload

- Export the 512 × 512 square and 1920 × 1080 landscape separately in sRGB. Preserve opaque edges if transparency is unnecessary. Check exported dimensions, compression and full-size face quality. Roblox distinguishes square icons, experience page thumbnails and Home recommendations. [Icons](https://create.roblox.com/docs/production/publishing/experience-icons) · [Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails)
- Before using artwork in a release, attach a game capture of its premise. For variants, name what changes in each image, such as chase layout versus character reveal. Record asset version, placement and date. Keep a log of impressions, qualified plays and average playtime where available. Compare qualified play through rate across the matching placement and date range. A historical artwork example gives no performance attribution.
- For personalization, follow Creator Dashboard's current supported dimensions and upload limits. Keep the set and release context in the log. Compare qualified play and average playtime alongside impressions. A variant shown to different audiences is not a matched before-and-after test. [Roblox Home personalization definitions](https://create.roblox.com/docs/production/publishing/thumbnails#home-page-personalization)

## Claude handoff example

Build one AI-generated square shot showing the Nuclear carrier and a separate AI-generated wide shot showing the reachable escape route. Use actual character/zone references to hold identity; a Blender pose/render may guide generation when hands or proportions fail. Produce reference captures, generation prompt and selected iterations, final, 100% and small contact sheets, and an annotated list of actual fixes. A reviewer must be able to trace the character design to the game and verify hand contact. Keep any factual value claim paired with an in-game capture. Use [[Square icon shot cards for Plunium]] and [[Render game assets for discovery art]].
