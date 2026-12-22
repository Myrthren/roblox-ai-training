# One-shot build brief

Use this when asked to make an original *Steal An Egg*-style game. The one-session target is a **small release-quality prototype**: spawn, read the route, steal, escape, bank, earn, upgrade, and do it again with a visible benefit. It is not a promise to ship a full game in one pass. All values here are proposed defaults, not measurements of the reference games.

## 1. Start with the right inputs

Use a scratch place or designated development checkout. Read the existing hierarchy, asset library and gameplay contracts. Prefer existing rigs, UI, conventions and save behavior over the defaults below. If starting fresh, choose original names and greybox with simple parts. Finished art follows [Plunium building style](../Zones%20and%20Maps/Plunium%20building%20style.md) and screens follow [Plunium screen UI style](../UI%20and%20UX/Plunium%20screen%20UI%20style.md). If Studio cannot be reached, finish what you can in the project, mark Studio evidence as blocked, and say exactly how to reproduce the pending tests. Never make up screenshots, timings or passes. Do not publish.

## 2. Starter slice: Relay Yard

| Piece | Build target |
| --- | --- |
| World | One compact zone, one safe pen, one visible bank point. A striped relay tower marks the prize bay from spawn. One direct escape lane and one wider loop split around the prize bay and reunite at the lit safe boundary. Keep the first prize visible at normal camera height before the player commits. |
| Prize | One compact, ceramic-shell collectible with a clear asymmetric silhouette and amber accent. Two pickup sockets use the same asset. Author supported carry poses and a readable bank-to-placement reveal. |
| Guard | One blocky maintenance guardian with a broad shoulder silhouette, contrasting status lamp and audible/visible warning. Pursue on theft, stop at the safe line, return to post. Beatable at starter speed; wider lane buys room at a time cost. |
| HUD | Cash and next upgrade price, one context-sensitive Grab/Bank action, a carry-state cue and a chase warning. Use text/shape as well as colour. Keep the prize and exit visible at narrow phone size. |
| Reward | Bank projects clear feedback and moves one unique reward into the pen. A real collectible visibly occupies the pen; no sample balance or pretend upgrades. |
| Upgrade | Buy the first movement upgrade at base and re-run the same route. Show the speed/price change immediately. If integrating into a real project, use its existing progression data instead of overwriting it. |
| Discovery asset | Render one square icon from the actual zone, prize and guardian poses. Use the existing icon checklist; don't draw alternate anatomy to fix a bad pose. |

### Greybox before decoration

Sketch the route from the player's view: spawn/safe pen → clear opening → relay landmark and prize bay → split escape lanes → lit safe boundary → bank. Use a flat, approximately 64 × 96 stud footprint if starting from scratch. Start with a 12-stud main lane, keep space for the camera on the turn into the base, and move geometry after checking it with the actual rig. Place the first pickup roughly 50–65 studs along the walkable path from spawn. Mark the guard's reach and the point where pursuit ends in the greybox before adding scenery.

### Proposed first-play values

- Start at **0 cash, 16 WalkSpeed**. First upgrade costs **60 cash** and raises WalkSpeed to **18**.
- Each successful bank gives **25 cash** immediately and adds one displayed collectible earning **1 cash per 5 seconds** while in the session. Pen holds **4**. Three clean banks guarantee the first upgrade without waiting; two can work after ten passive payout ticks in total. Idle income is optional, not required to progress. Don't add offline earnings for the scratch build.
- First theft is reachable in **20 seconds** without instructions. Target first bank within **90 seconds**, including one recoverable failure, and first upgrade within **3 minutes** of spawn.
- Start guardian tuning at **17 WalkSpeed** and **1.25 seconds** of visible warning/head start. Change layout, timing or speed after the actual playtest; those numbers are starting points, not success criteria. New players must be able to tell how they got caught and what to try next.

## 3. Build in this order

| Stage | Do this | Do not move on until |
| --- | --- | --- |
| A. Greybox | Put entry, prize, guard, split path and banking point in the real place. Walk the route with the intended camera. | A tester can point to the prize and what looks like safety, without a map. |
| B. Wire the loop | Make availability, carrier, reward IDs, deposit, earnings and purchases authoritative on the server. Clients present state. Add guard catch, expiry, drop/death/disconnect cleanup and clear outcomes for full pen. | A complete run changes real world/HUD state. Two clients contest one reward; the losing client gets clear feedback and nobody can bank twice. |
| C. Finish the first view | Replace gray geometry in the [Plunium building style](../Zones%20and%20Maps/Plunium%20building%20style.md), with one landmark. Show the owner one hero object and one prop before building the rest. Add anticipation, supported grab/carry, chase cues, bank reveal and visible upgrade payoff. | Colour and grayscale camera captures read at actual play distance; phone taps work without covering the action. |
| D. Verify and correct | Run a successful and failed run from fresh spawn, the narrow-phone test, and a two-client test. Re-run checks after correcting the worst issue; record one before/after. Export the icon last. | The [scorecard](11%20-%20Blind%20benchmark%20and%20scorecard.md) is filled from evidence, not intention. |

Do not add another zone, monetisation, trading, seasonal menus or a large roster to hide failures in this loop. For a scratch build, a reset on reconnect is acceptable if disclosed and it doesn't leave ghost ownership or duplicated rewards. For an existing game, exercise its actual save behaviour and preserve it.

## 4. Read only what you need next

- Gameplay states and tuning: [production specification](03%20-%20Production%20specification%20for%20Claude.md).
- Fix a weak egg, creature, zone or image: [task recipes and correction loops](07%20-%20Claude%20production%20tasks%20and%20correction%20loops.md).
- Capture and test: [Studio quality review](Studio%20quality%20review%20for%20the%20vertical%20slice.md).

## Copy/paste to Claude

> Read this brief and the linked scorecard. Build the first playable slice in the designated development project. If the project is empty, use Relay Yard. If it already has a game, adapt this sequence to its first zone using its real assets and contracts; keep changes isolated. Make the smallest complete version, test it, correct defects and return with the evidence before adding more content. Do not publish.
