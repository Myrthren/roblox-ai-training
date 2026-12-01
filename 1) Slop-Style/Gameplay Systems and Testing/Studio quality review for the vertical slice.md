# Studio quality review for the vertical slice

Use this as the acceptance sheet for one complete Plunium route. Pick one approach and carry example in the reference footage and time your own test sequence. Compare the cue ordering shown in [Break gameplay](https://playsurge.gg/breakdowns/break-and-steal-an-egg) and [Steal gameplay](https://playsurge.gg/breakdowns/steal-an-egg).

| Pass | Capture | Accept when |
| --- | --- | --- |
| Geometry | Renderer and default Studio camera, approach, central, exit | Landmark, prize and guard read as separate masses. Near rail and trim align. |
| Surface | Grayscale, colour, low graphics and dark scene | Route remains visible. Local accent is legible. Background and target render as different values. |
| Asset import | ¾, front, rear, idle, carry, maximum size | Materials and scales match source. No floating parts, incorrect normals or unintended penetrations. |
| UI | Desktop, narrow phone, gamepad focus, crowded base | Actions usable. State and icon labels read. Character, target and route stay visible. |
| Interactive loop | Approach, hit or take, reveal, chase, return and deposit | Graphics, sounds and economy state reflect the same events in the same sequence. |
| Failure and concurrency | Two clients, full pen, dropped item, timeout and reconnect | One authoritative outcome with appropriate player feedback. |
| Performance | Same two representative devices at fixed quality and scene content | Frame time, memory and replication compare against pre-change baseline. Inspect dense pets and effects. |

Save a scene ID, build revision, camera transform, device setting and sequence state with each screenshot. Measure before and after in the same view. Diagnose one layer at a time: camera and staging, silhouette, value, motion, UI hierarchy, then surface detail. Link corrected render and matching vanilla Studio capture. A stand-alone art render is one piece of evidence. The final review also requires a usable in-game loop. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) · [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/design)
