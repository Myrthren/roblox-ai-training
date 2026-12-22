# Measured HUD and menu anatomy

> These are studies of other games, for layout ideas. Build Plunium screens in the [[Plunium screen UI style]].

Coordinates are approximate and use a top-left origin. The menu and tool references are already cropped, so their measurements describe the captured panel. Use them to understand the visual hierarchy.

![Break opening HUD](https://r2.bloxron.com/break-and-steal-an-egg/images/Break-and-Steal-an-Egg-beginner.webp?v=20261004-1)

| Break opening HUD at 1024 × 538 | Approximate bounds x, y, width, height | What the layout achieves |
| --- | --- | --- |
| Shop and Index stack | 9, 213, 100, 76 | Two actions on a common left edge, separated by colour and icon. Both stay away from the avatar. |
| Primary Auto Swing | 400, 428, 224, 57 | One high-contrast action at bottom centre. The icon occupies a leading block and confirms the verb visually. |
| Tutorial arrow | 496, 121, 56, 65 | Directs attention to a world object with a white silhouette and dark border. |
| Right shortcut stack | 974, 223, 41, 93 | Secondary actions use pictures and take far less width than navigation. |
| Cash/Speed | x ≈ 9, y ≈ 460–529 | Several numbers can be read on a shallow strip, with separate glyphs for units. |

The centre at roughly x 400–650 and y 195–420 stays usable for the character, target and action. Avoid putting extended event text over this part of the scene. The tutorial arrow can disappear after successful first contact. [Starter screenshot and context](https://bloxron.com/break-and-steal-an-egg/beginner-guide)

![Break Index cropped panel](https://breakstealegg.wiki/images/gameplay/index-forest.webp)

At a 1024-pixel crop width, the magenta title occupies about 100 px of height and the details card takes about a quarter of the width. Its left group combines biome art, a 4 × 2 grid and progress bar. Unseen entries retain dark silhouettes. The selected card scales up the same asset and shows name, rarity and earnings, then reward and claim. The batch claim is a separate wide action. The right panel is legible because its imagery and stats are isolated from the grid. [Index screenshots and state](https://breakstealegg.wiki/index-rewards/)

![Steal growth drawer](https://files.bo3.gg/uploads/image/129864/image/webp-52476657e43ece74fbf82399103910e0.webp)

On the 1024-pixel review image, the Growing Eggs panel is roughly x 787–1010 and y 187–377. The title takes about 34 px and repeated rows about 42 px. Its outer width is about 22% of the frame. The viewport still shows the base and a large machine, while each row pairs an egg icon, time and progress bar. The observed progress text has a dark edge over green. The growth timer and gain ticks are competing signals when a hatch and training happen together. [Image source](https://bo3.gg/games/articles/steal-an-egg-gamepasses-guide)

See [[Roblox UI components and responsive layout]] for an original implementation with a distinct visual identity.
