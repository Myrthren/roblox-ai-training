# UI transitions and interaction specifications

> **Look:** use [[Plunium screen UI style]] for colours, fonts, outlines and window design. This page covers timing and server confirmation.

A dated Break account describes pickaxe input, egg health, hatch preview, claim, then visible guard pursuit. The Steal account describes carrying an egg across safety and growing it back at the base. Both rely on a visible state change after the server outcome. [Break gameplay sequence](https://playsurge.gg/breakdowns/break-and-steal-an-egg) · [Steal gameplay sequence](https://playsurge.gg/breakdowns/steal-an-egg)

| Transition | Client may show immediately | Client waits for authority before |
| --- | --- | --- |
| Aim or approach → swing | Press feedback and swing presentation | HP decrement, crack change and final break |
| Break → reveal | Anticipation and queued camera-safe effect | Final item identity, rarity, value and claim timer |
| Reveal → pickup | Input acknowledgement and pending state | Ownership, runner banner, Drop and carrier attachment |
| Pickup → safety | Show current carry, safe line and remaining time | Bank confirmation, inventory entry and income |
| Bank → upgrade | Open comparison and show cost/state | Deducting currency and showing equipped tier |
| Claim → collection complete | Disable repeated presses while pending | Marking claimed and awarding Speed/cash |

**Concrete HUD treatment for a new build:** display one dedicated interaction card with target name and key/touch glyph. On confirmed hit replace its subtitle with e.g. 7/12 integrity and mirror the new progress visually on the object. On reveal, clear redundant HP and hit effects so the result has a clean first read. On carry status, dismiss contextual offer panels and reserve the centre for the runner and route. On rejected input, clear its pending visual promptly and show a concise reason when the player can act on it.

Use server-relative timestamps for timers. Keep progress monotonic for each reward instance and clamp when clock samples change. Ordering tests should include duplicate state notifications, a delayed old reveal after a bank, cancellation while a modal is open, a drop behind an opaque dialog and a suppressed touch action on device. Verify world BillboardGuis use a sensible distance, an offset based on actual target bounds, and reduced density in crowded pens. Avoid scaling the label so hard with distance that it obscures a different character. Link views to the same selection and reward ID. See [[Carry and banking state design]] and [[HUD icons, labels and accessibility review]].
