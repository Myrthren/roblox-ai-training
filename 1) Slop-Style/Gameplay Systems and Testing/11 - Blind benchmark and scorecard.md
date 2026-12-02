# Blind benchmark and scorecard

The vault's quality rating rises only if a fresh agent produces a better result with it. This document separates a single build's quality from whether the vault caused an improvement. No runs have been recorded in this note.

## Build score (out of 20)

Score each row from 0 to 4: **0** missing or not evidenced; **1** partial; **2** functional but rough; **3** clear and reliable at the intended scale; **4** polished and demonstrated in all listed conditions. Review footage without knowing which run used RAT for the strongest comparison.

| Criterion | Evidence for a 4 |
| --- | --- |
| First-play clarity | Uncoached tester finds the prize, recognises danger and understands where to bank. Record spawn-to-prize and spawn-to-bank times. |
| Feel and pacing | Carry has believable contact; warning and escape are readable; bank/reward has clear feedback; the first upgrade feels earned and visibly changes a repeat run. Show success and one recovery. |
| Visual identity | Zone landmark, prize, guardian and safe route have distinct silhouettes, deliberate colour/contrast and scale. Desktop and phone captures show they belong in the same game. |
| Mobile and feedback | On a narrow phone viewport, intended tap targets work, no UI obscures the chase, and idle/carry/chase/bank/upgrade states are visible at normal scale. Clearly label emulation versus device testing. |
| Reliability and proof | Two clients contest one item; catching, drop or disconnect resolves it once; full pen behaves as specified; depositing and buying affect actual state; applicable save behavior is verified. |

**Prototype release gate:** minimum **16/20**, no row below **3**, successful desktop and phone-viewport runs, no blocker like double banking or an unreachable first purchase. A visual-only scene cannot pass. Attach one square icon proof if discovery art was in scope and apply its own checklist separately.

### Minimum playtest cases

| Start | Action | Expected outcome |
| --- | --- | --- |
| Fresh spawn, empty pen | Complete three clean banks without relying on idle income; buy once. | At least 75 cash before purchase; one 60 cash debit; speed changes from 16 to 18. Reward, balance, inventory and HUD agree. Repeat the route at upgraded speed. |
| Two clients beside one prize | Attempt to grab together. The winner banks and attempts to interact again. | One carrier and one bank for that reward. The loser and the repeat action do not pay. |
| Carry an unbanked prize | Get caught; repeat with loss of connection. | No cash or collectible awarded. The prize is safely reclaimed once. Any other client can continue. |
| Pen full | Arrive at bank holding a prize. | Clear feedback and a defined retry/storage path; no silent loss or delayed duplicate payout. |
| Narrow phone view | Tap Grab, carry, escape and tap Bank. | Action remains usable, key route and target visible, and state changes match desktop. |

## Compare the old approach with the new one

1. Pick a holdout theme such as **Floodgate Works** and specify only the player loop, platforms, deliverables and constraints. Do not hand the blind build the Relay Yard layout or a visual solution. Both builders get the same starting place/assets, model, tools, time budget and product prompt.
2. Start two fresh sessions with no project history. **A:** pre-upgrade RAT revision. **B:** RAT with the one-shot entry point and brief. Both can consult their assigned vault. Give neither manual correction, model selection hints or extra screenshots after starting.
3. Save each initial result after one build session, including corrections the agent made itself. Hold release scoring until this point. Compare **20-point quality**, **time to first playable loop**, **which gates failed**, and **number of human interventions**. A setup/Studio blocker invalidates the comparison; record it and rerun with equal access.
4. Aim for at least **+3/20** and a passing B run without more human intervention. Repeat on a second different theme before calling the improvement repeatable. Turn recurring failures into a sharper recipe or a counterexample, not another general tip.

## Evidence to retain

| Field | Record |
| --- | --- |
| Build | Model, vault revision, game revision or local place name, device/viewport and graphics settings, tools enabled, session time budget |
| Captures | Spawn view, continuous success and failed runs, narrow-phone HUD, two-client outcome, and before/after defect correction |
| Outcomes | Timing to first prize, first bank and first paid upgrade; server outcomes for competing claims and interruption; separate not-run checks |
| Scoring | Reviewer, five row scores with evidence links, total, gate result, one thing to preserve, one fix to make next |

After the first real run, promote the passing build and its correction examples to the gold-standard reference. Keep unpublished place files and recordings wherever the project owner has approved; don't add them to a public repository by default.
