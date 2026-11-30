# Guard pursuit tuning and playtest

Use [[Guardian reference studies]] for staging, then measure the chase with your actual movement. Pick up at the nearest and deepest nest. Record avatar position, distance to safety, guard start position and the frames for pickup, warning, movement, contact and bank. Repeat at three Speed bands and with low and high latency in Studio. The published labels are recommendations and capture different builds. [Map evidence](https://breakstealegg.wiki/zones/)

| State | Visible signal | Behaviour to verify |
| --- | --- | --- |
| Patrol | Broad idle pose, footstep radius | Route clear of nests and players at rest |
| Alert | Head turns and distinct audio cue | Threat triggers once and identifies the correct carrier |
| Pursuit | Run loop, clear boundary and carry HUD | Catches use a consistent, visible contact zone |
| Bank or lost target | Guard return pose, quiet audio mix | Pursuit stops at the intended boundary, including after death or disconnect |

For a simple straight-route sanity check, a carrier at 22 studs/s needs about 8.2 s to cover 180 studs. A guard moving 26 studs/s closes 4 studs/s. With a 34-stud lead after alert and a 4-stud catch radius, the guard reaches contact after roughly 7.5 s. That run loses by about 0.7 s unless geometry or a timing change adds separation. These are original prototype numbers. Replace them with measured carry and guard speeds, including acceleration and turns.

Tune starting distance or alert timing first, then movement. Compare an underlevel failure with a recommended-level win. The losing run should have a recognizable cause such as a late turn or insufficient speed. In a multiplayer pass verify simultaneous pickups, visible drops, safe boundaries and loss of carrier ownership. Avoid using the animation's rendered claws as the only collision reference. Display outcome after the authoritative result. See [[Carry and banking state design]].
