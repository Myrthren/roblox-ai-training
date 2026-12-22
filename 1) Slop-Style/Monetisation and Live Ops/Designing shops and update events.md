# Designing shops and update events

> Build shop windows and cards in the [[Plunium screen UI style]].

## Shop spec

For every item record artwork, acquisition path, visible effect, price source, eligibility, ownership type, delivery and retry behaviour. Show a cash route clearly whenever it exists and only show a paid skip after a player understands what will be skipped. Gate premium purchases and paid random items per Roblox guidance. For paid random items check required odds disclosure and restrictions before implementing the feature. [Roblox paid random items guidance](https://create.roblox.com/docs/production/monetization/paid-random-items)

For Steal a Character, a non-random Overdrive upgrade can show a thumbnail of the red treadmill, the gain change and the owned/equipped state. Confirm its effect in the first manual training run. Avoid copy that claims upgrades increase earnings when they affect Speed instead. In offline and insufficient-cash states keep the card readable and disable the unavailable action.

## Original event plan

A **Containment Drill** can use an event board at hub, a single visible timer, an altered guard patrol and a thematic cosmetic reward. The event preview should show location, start and end times, and whether a nearby zone changes. The shared trigger starts the world update, then a short banner tells players where to act. End with a visible return to normal patrol and a way to claim earned rewards if that is part of the design.

Record start, active, finished and unclaimed states. Test join halfway through, reconnect after reward, switch server near the end, and continuation of a run across the event boundary. Keep the base loop playable and clearly flag when a reward no longer appears. Compare observed timing and spawn cues in [[Shop and event reference studies]].
