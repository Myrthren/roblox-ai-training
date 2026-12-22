# HUD and menu implementation

> **Look:** use [[Plunium screen UI style]] for colours, fonts, outlines and window design. This page covers states and behaviour.

For annotated panel bounds, Roblox component details and server-confirmed transitions, see [[Measured HUD and menu anatomy]], [[Roblox UI components and responsive layout]] and [[UI transitions and interaction specifications]].

## Screen state contract

| Game state | Reserve screen space for | Clear or condense |
| --- | --- | --- |
| Safe hub | Speed, cash, income, next upgrade, inventory | Guard alert and drop controls |
| Approach | Zone entrance, nearby object cue, relevant skill | Long event copy and unrelated promos |
| Breaking | Held tool, selected target, HP and Auto Swing | Gain popups near target |
| Revealed | Subject silhouette, rarity and income, claim affordance | Nonessential world labels |
| Carrying | Visible carried subject, escape direction, warning and Drop | Shop prompts and idle earnings spam |
| Bank confirmed | Brief success, updated inventory and then hub state | Carry banner and timer |

Compare context changes with the annotated clips at [Steal 02:27–02:40](https://playsurge.gg/breakdowns/steal-an-egg) and [Break 01:25–02:14](https://playsurge.gg/breakdowns/break-and-steal-an-egg). Their published screen descriptions identify distinct world, carry and menu states.

## First mobile prototype

Preview a narrow mobile layout at 390 × 844 CSS-equivalent pixels in the design file and confirm actual Roblox viewport dimensions and controls on a device. Start with touch hit regions of at least 44 × 44 design pixels and a clear gap between movement and irreversible actions. Keep the target area open in landscape and portrait if your experience supports both. Unit suffixes should keep stable width. Test cash at three and nine digits and at maximum display suffix. Set the main number’s bounds before adding outlines or scaling so its glyphs never cover the stat icon.

Shop card order is item picture, title, one stat change, then action. Display equipped, affordable, unavailable and insufficient-cash states. Index card order is identification, collection progress, reward and claim. Store claim state per entry across refreshes. The client should avoid showing a successful purchase or claim before confirmation.

Use full-colour sticker icons with a consistent black edge, as in [[Plunium screen UI style]]. Differentiate cash from Speed through the glyph shape first and hue second. Keep counters reachable visually while avoiding the joystick and jump regions. Verify pointer, gamepad focus and touch in Studio before reviewing decorative colour. [Roblox UI documentation](https://create.roblox.com/docs/ui)
