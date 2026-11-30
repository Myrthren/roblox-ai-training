# Carry and banking state design

Design around public outcomes documented in [[Gameplay reference studies]]. Use the repository's existing services and save format where possible. Define one authoritative state transition for each reward and make retries return the already resolved outcome.

| State or event | Server owns | Client shows |
| --- | --- | --- |
| Available | position, eligibility and expiry | target label and prompt |
| Breaking | accepted action, damage, last contact and HP | frame-aligned crack update |
| Revealed | one committed creature roll and claim expiry | result, rarity and value |
| Carried | owner, expiry, visual attachment and source | prop/rig on avatar, carry HUD |
| Deposited | receipt, inventory record and slot status | bank acknowledgement, updated totals |
| Dropped or lost | single disposition and any new availability | clear loss or renewed target |

At the boundary apply a single transaction in the current server: check ownership and state, reserve the destination, register a receipt under the item ID, consume carry, add the reward and update the visible inventory from authoritative data. For persisted data, use the project's existing profile locking and idempotent save path. Keep retry returns keyed to the receipt. For a full pen, follow the game's policy on spare inventory or blocked placement and preserve the user's item accordingly. Keep income activation separate from initial ownership if that matches the game's loop.

## Studio acceptance table

| Test | Expected evidence |
| --- | --- |
| Two clients claim one creature | One carry and one consistent loss response |
| Boundary touched twice | One deposit and one currency/accrual registration |
| Drop and deposit during same update | A single final state and reason |
| Delay or reconnect after commit | Same inventory receipt and one creature |
| Full storage, upgrade or death mid-run | Defined result visible to player with no silent loss |
| Phone viewport and poor connection | Same carry outcome, readable status, no duplicate effects |

Run with two local clients and phone emulation through the game's ordinary entry point. Attach both player views and an outcome summary. Compare the cue-to-state fidelity from [[HUD and menu implementation]] and the timing in [[Guard pursuit tuning and playtest]]. [Roblox Studio testing modes](https://create.roblox.com/docs/studio/testing-modes)
