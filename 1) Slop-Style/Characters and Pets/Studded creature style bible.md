# Studded creature style bible

**Use this before modelling any guard, pet, boss or hero prop.** It comes from three clips the project owner supplied on 19 December 2026 as the target look. To build one, go to [[Studded creature build pipeline]].

| Clip | Creator | What it gives us |
| --- | --- | --- |
| [Weak versus strong creatures](Creature%20video%20references/Clips/Weak%20versus%20strong%20creatures.mp4) | studforge__ on TikTok | Three bad models, then five strong ones in the same scene |
| [Boss creatures and attacks](Creature%20video%20references/Clips/Boss%20creatures%20and%20attacks.mp4) | obsicorestudio on TikTok | Three faceted bosses with full attack animations |
| [Kraken full workflow](Creature%20video%20references/Clips/Kraken%20full%20workflow.mp4) | demonic_moons_01 on TikTok | A complete build from references to Roblox, plus colour variants |

**How sure is each statement?** *Seen* = visible in a frame. *Measured* = taken from pixels, so about ±15% because of perspective, lighting and video compression. *Rule* = our own decision. These are style studies: make original creatures, never copies.

## The look in one paragraph

A **big readable animal shape** built from a few heavy masses, covered in **large overlapping pointed pieces** (leaves, feathers, plates), painted in **three or four strong colours with painted light and shadow**, with **one glowing accent colour** placed on purpose, and a **small, even grid of Roblox studs over the whole skin**. The studs are the surface. They are never the shape.

## 1. What separates weak from strong

![Weak models](Creature%20video%20references/Weak%20models%20to%20avoid.jpg)

The first clip shows these as the "bad" examples. The blue golem **has studs and still looks bad**, so studs do not rescue a poor shape.

| Weak model (seen) | Strong model (seen) |
| --- | --- |
| Each body part is one untouched box, ball or cylinder | Each limb swells and narrows: shoulder, elbow, wrist, hand |
| Parts just touch or float; the green dragon's wing is not attached | Joints are buried under fur, leaves, cuffs or plates |
| One flat colour per part | Dark base, mid tone and light tips inside the same colour |
| Eyes are squares stuck on a flat face | Eyes sit in a socket under an angry brow |
| Legs are straight posts of even width | Legs have thigh, knee, shin and a wide foot with toes or claws |
| Same level of detail everywhere, or none | Detail packed at head and shoulders, calmer belly and legs |
| Studs large and only on some parts (golem torso yes, arms no) | Studs small, even and on nearly every skin surface |
| Stands like a table | Has an attitude: hunched, braced, head lowered, one paw forward |

## 2. The ten rules

1. **One-sentence idea: animal + material + job.** "Gorilla made of jungle leaves." "Bull made of cooling lava." "Wolf made of corn." If the sentence is dull, the model will be too.
2. **Silhouette first.** Filled in solid black at 96 px, the species and the special feature must both read. Every strong creature has one shape that breaks the outline: tree antlers, moon horns, orb tail, spine row, wing fan, claws.
3. **Exaggerate one mass.** The gorilla's forearms, the minotaur's fists, the kraken's claws, the wolf's mane. Push it until it feels slightly too big.
4. **Three sizes of shape.** Large (torso, head, limbs), medium (plates, leaf clumps, horns), small (teeth, claws, gems, flowers). Aim for about 5–8 large, 15–40 medium and only a few small groups.
5. **Cover with overlapping pointed pieces.** Leaves, feathers and fur are separate chunky shards laid like roof tiles, pointing away from the head. They are thick, faceted and few. Never use thin hair cards or tiny noise.
6. **Faceted, but not blocky.** Flat planes are visible on horns, rocks and leaf tips, while big muscles stay rounded.
7. **Paint light and dark into every piece.** Dark at the root and in the cracks, lighter at the tip and top edge. This is why they look rich before any lighting.
8. **One glow colour, in a few planned places.** Eyes, then cracks or gems, then one hero object. Roughly 5–15% of the visible body.
9. **Studs stay even everywhere.** Same size on head, chest, hand and leaf, running straight across colour changes.
10. **The face reads angry from far away.** V-shaped brow, small bright eyes, strong muzzle or beak, visible teeth or tusks.

## 3. Studs: the exact treatment

![Studs on gorilla and wolf](Creature%20video%20references/Close-up%20-%20studs%20on%20gorilla%20and%20wolf.jpg)

- **Shape (seen):** small raised *squares* with soft edges. One side catches light and the opposite side is dark, giving an "L" look.
- **Size (measured):** about 14 px apart on a gorilla about 565 px tall, so **roughly 40 studs fit in the creature's height**. The wolf looks similar by eye, at about 40–45. Each raised square fills a bit under half of its cell.
- **Rule:** `stud spacing = creature height in studs ÷ 40`.

| Creature height in Studio | Stud spacing to use |
| --- | --- |
| 8 studs | 0.2 |
| 10 studs | 0.25 |
| 14 studs (our Raptor at its 1.5x size) | 0.35 |
| 20 studs (boss) | 0.5, the size of the existing "2022 Small Stud" |
| 40 studs (giant) | 1, the size of the existing "2022 Stud" |

- **They ignore the paint (seen):** on the hand, the same grid runs from tan skin into green fur without a break.
- **They change angle between surfaces (seen):** straight on the chest, diagonal on the fingers. A slight mismatch where surfaces turn is normal and looks fine.
- **Where they fade out (seen):** teeth, claws, necklace spikes, moons, lanterns, orbs and very small leaves are smooth or nearly smooth. Skin, fur, rock, bark and large leaves carry studs.
- **Contrast (seen):** clear on mid-tones (gorilla chest, wolf), faint on near-black (bull, drake). They should never be the first thing you notice.
- **They are added in Roblox (seen):** the kraken is smooth in Blender and studded after import.

![Smooth in Blender, studded in Roblox](Creature%20video%20references/Close-up%20-%20studs%20appear%20only%20in%20Roblox.jpg)

The three bosses in the second clip show **no studs at all**: same family, smooth facets. **Rule for Steal a Character: use studs**, because the owner wants them and the rest of our world has them.

## 4. Colour recipe

Swatches are *measured* from the video, so they already include light and shadow. Use them as ranges, not exact paint codes.

| Creature | Darkest | Main | Light | Second colour | Glow |
| --- | --- | --- | --- | --- | --- |
| Forest gorilla | `#0B231B` | `#18592B` | `#4E9610` → `#95C927` | Skin `#795A41` → `#AA8D6E` | Orange eyes and cheek marks |
| Scarecrow mage | `#0F0872` | `#150BAD` | `#3212EA` | Straw `#795418` → `#AC8727` | Moon `#F6ED90`, runes `#BF6CE1` |
| Blossom deer | `#391A0E` | `#82421F` | `#BF713E` → `#E6AE6C` | Leaf `#086F5B` → `#0CA881` | Mint `#0EE3A8`, yellow lanterns |
| Mushroom drake | `#0C062B` | `#18154D` | `#2A1776` | Caps `#A70ACE` → `#E63DEE` | Cyan-mint frill, cracks, orb |
| Lava bull | `#0A0814` | `#111637` | `#31325B` | Belly `#3B040E` → `#890F1E` | `#D51F0E` → `#FA7218` |
| Corn wolf | `#743E08` | `#DFA507` | `#F9D512` → `#F7E463` | Leaf `#496D0D` → `#96A31E` | Small orange eyes only |
| Storm phoenix | `#21234C` | `#2B2FA2` | `#626FE8` | Gold `#A47746` → `#EFDA90` | `#1192EE` → `#28DEFA` |
| Molten minotaur | `#2A0910` | `#703F56` | `#A26E86` | Gold `#F8CD6F`, cloth `#851412` → `#DE271E` | `#F57319` |
| Scarab guardian | `#0C1207` | `#124C10` | `#69C306` | Gold `#B09239` → `#E2D67D` | `#C5F315` |
| Kraken (in Blender) | `#29354C` | `#574A98` | `#8F72DD` → `#A982F8` | Teal `#355272` → `#3D889B` | Cyan suckers, pure green marks |

**What these have in common**
- **Dark is never grey or plain black.** The bull's "black" is navy. The drake's is deep violet. The gorilla's is blue-green.
- **The colour shifts as it gets lighter.** Green moves toward yellow. Brown moves toward orange, then cream. Blue moves toward violet or cyan. Do not just add white.
- **Main colour about 60%, second about 25–30%, accent and glow about 10–15%** (rule, based on the frames).
- **The second colour is a clear contrast:** green and tan, navy and gold, brown and mint, purple and teal.
- **A pale spot pulls the eye to the face:** white muzzle on the wolf, white spikes under the gorilla's chin.
- **Gold is always three tones:** brown crease, mid gold, pale cream edge.

## 5. Glow, gloss and painted light

![Glow and gloss](Creature%20video%20references/Close-up%20-%20glow,%20gloss%20and%20spots.jpg)

- **Cracks (seen):** thick zig-zag lines with clear corners. They branch once or twice, run *down* the limb, and get thinner toward the end. They are connected paths, not scattered scratches.
- **Colour inside a glow (seen):** red edge and orange middle on lava; blue edge to cyan or white centre on the phoenix. One flat neon colour looks cheap.
- **Bloom is tight (seen):** a thin halo close to the line, and the body stays sharp. The kraken's "Regular" shot has so much bloom that it hides its own suckers, so treat that level as too much.
- **Gloss (seen):** only the deer's jade leaves are shiny, which makes them look like gemstones against matte bark. Use gloss on one material, never on everything.
- **Spots (seen):** pale uneven blobs on the purple mushroom caps, in mixed sizes. A cheap way to make a big plain plate interesting.
- **Painted shadow (seen):** on the kraken, dark under every plate and a light line along every plate edge. The clip captions this stage "colorize and bake shadows".

## 6. Creature breakdowns

### Forest gorilla and scarecrow mage
![Gorilla and scarecrow](Creature%20video%20references/Forest%20gorilla%20and%20scarecrow%20mage.jpg)

**Gorilla — the best single target for our guards.**
- Proportions (measured): shoulder width about 70% of height; head a little over a quarter of height; fists reach about 80% of the way down; each hand is nearly as wide as the head; legs are short and thick.
- Build order: barrel chest with a split line, separate belly, two huge arms, short trunk legs, head set *forward and low* with almost no neck.
- Leaves: large shards form a shoulder cape, a mohawk and forearm tufts. Dark green underneath, lime on top.
- Story pieces: tooth necklace on a cord, vine wraps on both forearms and waist, orange cheek marks. All attach at a joint or edge, so they also hide seams.
- Face: cream brow ridge in a V, orange eyes, two white tusks pointing up from a heavy lower jaw.

**Scarecrow.** Thin limbs are made interesting by *breaks*: straw bursts at neck, wrist, knee and ankle. Cape and hat are torn zig-zag sheets with real thickness. Two big moon horns give the outline. It floats above its shadow, which suggests magic at no cost.

### Blossom deer and mushroom drake
![Deer and drake](Creature%20video%20references/Blossom%20deer%20and%20mushroom%20drake.jpg)

**Deer.** A plain brown deer plus one spectacular idea: the antlers are bonsai trees with jade leaf clouds, pink flowers and hanging lanterns. The antlers take up around a third of the total height and most of the detail. The body stays calm, with chest fur shards and a jade mane that repeats the antler colour. A few small mint gems on the legs connect top and bottom.

**Drake.** Low front, high shoulders, one paw forward. Mushroom caps act as armour: one on the head, a stack on the shoulders, and a row shrinking down the back and tail. **Big to small along a line** is a reusable trick. The bright fan-shaped frill sits directly behind the dark face, so the face always reads. The tail ends in a glowing orb held by petals, which balances the head.

### Lava bull and corn wolf
![Bull and wolf](Creature%20video%20references/Lava%20bull%20and%20corn%20wolf.jpg)

**Bull.** The body is a pile of rounded boulders with pointed tops, tallest over the shoulders. Spine rocks shrink toward the tail. Horn *tips* glow while horn roots are rock. A dark red belly separates the front legs from the body. Grey light on top of each rock stops the dark mass turning into a blob. Hooves are split into chunky blocks with small gaps.

**Wolf.** The coat is layer on layer of pointed husk shards, longest at neck and chest. Corn cobs replace the spine ridge. Red poppies sit in the coat as three dots of contrast. **Bare brown legs** give the eye somewhere to rest. White face mask, dark eye socket, orange eye. Toes are separate lumps, each with one thick white claw.

### The studded line-up
![Line-up](Creature%20video%20references/Studded%20animal%20line-up.jpg)

Chunkier, more toy-like and closer to a pet than a boss: sabre-tooth, mammoth, horned reptile and bird. Colours are flatter with sharp borders, plus a thin dark outline. Big heads and feet, short bodies. **Use this simpler level for ordinary collectible animals** and the gorilla level for guards.

### The bosses
![Phoenix](Creature%20video%20references/Storm%20phoenix.jpg)
![Minotaur](Creature%20video%20references/Molten%20minotaur.jpg)
![Scarab](Creature%20video%20references/Scarab%20guardian.jpg)
![Jewellery](Creature%20video%20references/Close-up%20-%20chest%20jewellery.jpg)

These three clearly belong to one set. The shared kit (seen):
- **Diamond gem on the chest** in a thick gold frame. The minotaur and scarab repeat it on the belt.
- **Gold trim with thickness:** collar, cuffs, knee points and ankle rings. Trim marks each joint and hides the seam.
- **Squared spiral ornaments** beside the gem on the phoenix and minotaur.
- **Crown or crest**, plus a **floating ring or orb** above the head.
- **Pointed cloth panels** with gold edges on the minotaur and scarab.
- **Dark body, one saturated body colour, gold, one glow.** The colours and animal change; the kit stays.

**Rule:** give our zone guards one shared kit of two or three parts in the same way, so they look like a family. Design our own motif instead of this diamond and spiral.

### Kraken
![Kraken](Creature%20video%20references/Kraken%20in%20Roblox.jpg)

- Reads at a glance because it has three clear parts: tall crowned head, two giant claw arms, curtain of tentacles.
- Arms and tentacles are **stacked overlapping rings** that shrink toward the tip. This looks detailed and suits bending.
- The underside is a different colour with a row of suckers that shrink with the limb.
- Markings (diamond, stripes, triangles) follow the plates instead of floating across them.
- **Colour variants:** Gold swaps all paint to yellows and turns the suckers brown so they still read. Scrambled and Bloom change the main colour and the glow. Same model, new colours: the same trick would suit our rare versions.

## 7. How they move

![Phoenix attack](Creature%20video%20references/Motion%20-%20phoenix%20attack.jpg)
![Minotaur attack](Creature%20video%20references/Motion%20-%20minotaur%20attack.jpg)
![Scarab shells](Creature%20video%20references/Motion%20-%20scarab%20shells.jpg)

Times are read from frames half a second apart, so they are approximate.

| Creature | Wind-up | Action | Return |
| --- | --- | --- | --- |
| Phoenix | 0–1.5 s wings spread, feathers glow | 2–3.5 s long feathers detach and line up in the air; 3.5–5 s they stab the ground in a ring around it | 6–6.5 s feathers are back on the wings |
| Minotaur | 7–8 s hunched; 8–9.5 s arms open, chest gem flashes | 10–11 s halo rocks fly to the fist and become a hammer; 11.5 s raised overhead; 12 s slam with rock debris | A glowing ring stays where the rocks were |
| Scarab | 13–14 s wing shells closed | 14–14.5 s shells break off, bright wings open; 15–16.5 s shells circle on the ground, sickles flash | 17.5–18.5 s shells climb back on |

**Lessons**
1. **The attack uses parts of the body.** Feathers, halo and shells become the weapon. Plan those as separate pieces from the start.
2. **Flash the gem or eyes just before the hit.** A clear warning for the player.
3. **The wind-up is longer than the hit.** About 1–1.5 s to prepare, then a fast strike.
4. **Feet stay planted** while shoulders, head and arms do the work. That reads as heavy.
5. **End close to the first pose** so it loops cleanly.
6. An idle can be small: breathing, a slow head turn, a tail or leaf sway. The corn wolf blinks.

## 8. Staging, so we judge fairly

All strong shots use a plain floor, blue sky, one sun, a clear shadow and a ¾ or front view. Shadows are blue or violet, not black. **Always compare our model in a setup like that** before judging it inside a zone.

## 9. Where our guards fall short today

Checked in Studio on 19 December 2026.

![Our Raptor](Creature%20video%20references/Our%20Raptor%20with%20stud%20test.jpg)

*This picture has the normal stud material added as a test. The live guard is plain smooth plastic.*

| | Our nine guards (checked) | Target |
| --- | --- | --- |
| Construction | 29–51 separate pieces per guard | One connected skin, plus separate glow and weapon pieces |
| Colour | One flat colour per piece, no textures | Painted dark-to-light in every region |
| Surface | Smooth plastic, no studs | Even studs, about 40 per height |
| Joints (Raptor) | Visible balls and springs | Hidden by fur, plates or cuffs |
| Movement | Rigid pieces, no bones | Bones; the kraken uses about 60 |
| Idea (Raptor) | "Robot raptor" reads as a kit of parts | Animal + material + job |

**Adding studs to the current guards will not fix them.** The test shows that shape, paint and joints come first.

## 10. Use the same rules for zone props

These are our proposals, not things shown in the clips. Same method, smaller effort: one clear idea, chunky shape, painted dark-to-light, one glow or gloss accent, even studs.

- **Candy:** lollipop as a thick swirled disc with a fat rounded rim and a slightly bent stick. Glossy candy against matte wafer, with gloss on the sweet only.
- **Volcano:** the bull's recipe. Rounded boulders with pointed tops, navy not black, grey light on top, connected cracks that run down.
- **Jungle:** the gorilla's recipe. Big two-tone leaf shards and thick vines, not thin grass.
- **Cyber and Crystal:** the phoenix's shards. Long faceted shapes, dark at one end and glowing at the other.
- **Heaven:** gold in three tones with a brown crease, on a few large shapes.

Use one stud size across a whole prop family. The ÷ 40 rule is for creatures; large scenery should match the stud size of the ground around it.

## 11. Score before it goes in the game

Give each line 0, 1 or 2. **Fix anything at 0. It needs 17 of 20 or more.**

1. Species and special feature read in solid black at 96 px.
2. One mass is clearly exaggerated.
3. Large, medium and small shapes are all present, with calm areas left.
4. No floating parts, visible ball joints or untouched boxes.
5. Every colour area goes from dark to light, with a colour shift.
6. No more than four colour families, including glow.
7. Glow covers under about 15% and the model still looks right with bloom off.
8. Studs are even, correctly sized, and weaker than the shape.
9. The face is readable and angry at normal game distance.
10. It holds up beside the gorilla picture in the same lighting.

Related: [[Studded creature build pipeline]] · [[Model decomposition from gameplay frames]] · [[Blender to Studio asset pipeline]] · [[Guardian modelling and telegraph tests]] · [[Creature and character reference studies]]
