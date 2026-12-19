# Studded creature build pipeline

The method for reaching the look in [[Studded creature style bible]]. The order follows the kraken clip, with the stud step worked out from tests in our own Studio on 19 December 2026. **No full creature has been built this way yet.**

## What the clip shows

![Build 1](Creature%20video%20references/Kraken%20build%201%20-%20Meshy%20to%20low%20poly.jpg)
![Build 2](Creature%20video%20references/Kraken%20build%202%20-%20colour,%20pattern,%20bones.jpg)
![References and import](Creature%20video%20references/Kraken%20references%20and%20import.jpg)

| Time | Stage on screen | Number shown |
| --- | --- | --- |
| 5–7 s | Collect image and video references of one creature | 7 pictures |
| 7–10 s | Claude builds it with Meshy | 45 credits |
| 10–11 s | Clean the mesh in Blender | – |
| 11–13 s | Make it low poly | under 7k triangles |
| 13–15 s | Colour it and bake shadows, smooth shading | – |
| 15–16 s | Draw the patterns in GIMP | – |
| 16–18 s | Rig and animate in Blender | about 60 bones |
| 18–20 s | Import to Roblox | – |
| 20 s | Add the glow in Roblox | – |

The clip does not explain how the studs were added. The tests below answer that for our own game.

## The stud problem, tested

**Trap: a mesh with a texture on it does not show the stud material.** Studio gives no warning.

![Texture hides studs](Creature%20video%20references/Test%20-%20texture%20hides%20studs.jpg)

*Green, left: no texture, studs show. Middle two: "2022 Small Stud" and "2022 Stud" are set, but the texture hides them.*

| Method | Result in our Studio | Use it? |
| --- | --- | --- |
| Texture on the mesh + stud material | Studs vanish | No |
| `SurfaceAppearance` with only a stud normal map | Paint vanishes, no even studs | No |
| **Colours stored in the mesh (vertex colours) + stud material** | Even, lit studs running across colour changes, like the gorilla | **Yes, first choice** |
| Texture on the mesh + `Texture` objects on all six faces | Paint stays and a pattern tiles evenly on top | Yes, when fine painted detail is needed |

![Vertex colours keep studs](Creature%20video%20references/Test%20-%20vertex%20colours%20keep%20studs.jpg)

*Same test mesh. Left spacing 1, right spacing 0.5.*

**Method A, vertex colours.** Set `Color` to white, or it tints the paint. Leave `TextureID` empty and add no `SurfaceAppearance`. Colour detail is limited by the number of points in the mesh, so put real edges where colours must change sharply.

**Method B, painted texture plus overlay.** The overlay image must be **see-through**: only the light edge and dark edge of each stud, with nothing between. We do not have one yet. The normal stud image is solid and turned the model pale. Its light and dark edges are fixed in the picture, and it adds six objects per mesh.

**Not tested yet:** vertex colours surviving a real Blender-to-Studio import (our test mesh was made inside Studio), either method on a mesh with bones, and the speed cost in a full server. Check these on the first creature.

## Step by step

### 1. Brief and references
Write one line: *animal + material + job*. Collect 4–7 images: front, side, back, ¾, one for colour and one for surface. Choose the four colours and the glow colour now, using the table in the style bible.

### 2. Generate the shape
Ask for a clean shape without studs or text. Studs should come from Roblox, where they stay even.

Prompt pattern (600 characters at most):

> Stylized low poly game creature, [animal] made of [material]. Huge [exaggerated part], [pose attitude]. Body covered in large thick overlapping pointed [leaves/plates/feathers], chunky faceted shapes, clear separate toes and claws, angry V brow, strong muzzle. One feature: [horns/antlers/spine row]. Simple big forms, smooth surfaces, closed solid mesh, legs apart, arms away from body, mouth slightly open. No base, no text, no studs, no thin hair, no tiny details.

```powershell
meshy image-to-3d create --image-url ".\refs\front.png" --should-texture false --target-formats glb --format json
```

- Work out the cost first and get the owner's OK before spending. `meshy make "<prompt>" --dry-run` gives a free estimate for the textured version.
- Listed price on 19 December 2026: 20 credits for shape only, 30 with a texture. Shape only is the better start, because method A uses our own paint.
- Use `multi-image-to-3d create --image-urls front.png,side.png,back.png` when you have matching views.
- `--pose-mode a-pose` (on `image-to-3d` and `text-to-3d`) is for upright two-legged creatures. Leave it out for four-legged ones.
- On this PC the tool prints a crash line and exit code 127 *after* a good result. **Read the result, and do not run a paid command again because of it.**
- Before selling anything made with it, check that the Meshy plan's licence allows that use.

**Stop here and look.** Compare it in solid black beside the reference. If the silhouette is wrong, change the prompt or the reference. Cleaning a bad shape wastes time.

### 3. Clean and reduce in Blender
1. Delete loose bits, merge doubled points, close holes, fix inside-out faces.
2. Separate anything that must move or glow alone: eyes, gems, orb, crack strips, weapon, halo, detachable feathers.
3. Reduce. Keep points on the silhouette, face, hands and joints. Remove them from the belly, back and inner legs.
4. Keep two or three rings of points at every elbow, knee, neck and tail joint so it can bend.
5. Smooth shading overall, with sharp edges on horns, claws, rocks and leaf tips.

| Type | Triangle target (our starting rule; the kraken was under 7k) |
| --- | --- |
| Ordinary pet or collectible | 1,500–3,000 |
| Zone guard | 5,000–7,000 |
| Boss, one at a time | up to 10,000 |
| Small prop | 150–600 |
| Landmark prop | 1,500–4,000 |

### 4. Paint
Do this in order, using a face-corner colour attribute in Blender:
1. Block in flat colours by region. Check that the four colours already look good.
2. Darken roots, cracks, underarms, belly and under every overlapping plate. Shift the colour as well as the brightness.
3. Lighten tips, top edges and the brow.
4. Add a soft whole-body fade: slightly darker at the feet, lighter at the head and shoulders.
5. Add at most two marking types (stripes, spots, cheek marks), following the form.

Leave out strong one-sided light, because Roblox adds its own.

### 5. Bones and movement
- Four-legged guard: roughly 25–35 bones as a starting point. Add chains for a tail, mane or tentacles. About 60 is the kraken's level, for a boss.
- Pin horns, skull and rocks to a single bone so they never stretch.
- Make idle, walk, run, alert, strike and sleep. Use the timing lessons in the style bible.
- Test the strike and sleep poses early, because extreme poses show bad joints first.

### 6. Import and surface in Studio
1. Import, check that it stands on the ground and faces forward, and compare its height with a player.
2. Create one stud material per size, then apply it to skin pieces only. This script has not been run on a finished creature yet:

```lua
-- Edit mode. Makes a correctly sized stud material for one creature.
local MaterialService = game:GetService("MaterialService")
local model = workspace.NewGuard -- change this
local glow = { Eyes = true, Cracks = true, Gem = true } -- glowing pieces
local smooth = { Teeth = true, Claws = true } -- pieces without studs

local height = model:GetExtentsSize().Y
local spacing = math.max(0.1, math.round(height / 40 * 20) / 20) -- nearest 0.05
local name = ("Creature Stud %.2f"):format(spacing)

if not MaterialService:FindFirstChild(name, true) then
	local source = MaterialService:FindFirstChild("2022 Stud", true)
	local variant = source:Clone()
	variant.Name = name
	variant.StudsPerTile = spacing
	variant.Parent = source.Parent
end

for _, part in model:GetDescendants() do
	if part:IsA("MeshPart") then
		if glow[part.Name] then
			part.Material = Enum.Material.Neon
		elseif smooth[part.Name] then
			part.Material = Enum.Material.SmoothPlastic
		else
			part.TextureID = "" -- a texture would hide the studs
			part.Color = Color3.new(1, 1, 1) -- white keeps the mesh's own paint
			part.Material = Enum.Material.Plastic
			part.MaterialVariant = name
		end
	end
end
```

Use this only on a newly imported creature with painted vertex colours. **On one of our current guards it would turn the body white.** Stud size is fixed in world units, so run it again after changing the model's scale.

3. Glow: separate Neon pieces in two or three related colours (red, orange, yellow) instead of one flat strip.
4. Simple collisions, and no shadows from small pieces.

### 7. Prove it
Capture four pictures in a plain staging setup: ¾ front, side, back and normal player distance. Add one inside the zone and one with bloom off. Put the ¾ picture beside the gorilla and fill in the score sheet. **Show the owner one finished creature before starting a second.**

Check speed too. The game has already needed one lag pass, so a new guard should have *fewer* pieces than the 29–51 it replaces.

## Suggested first build

One creature, start to finish: a **zone guard using the lava bull's recipe** for Volcano, with an original animal and motif. It tests the hardest parts (dark colours, cracks, big mass, four legs) and gives a clear before-and-after with our current guard.

Related: [[Studded creature style bible]] · [[Blender to Studio asset pipeline]] · [[Volcano — zone redesign brief]] · [[Guard pursuit tuning and playtest]]
