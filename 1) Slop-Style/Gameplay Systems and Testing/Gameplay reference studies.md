# Gameplay reference studies

| Checkpoint | Steal An Egg footage account | Break and Steal an Egg footage account | Implementation question |
| --- | --- | --- | --- |
| World action | Interaction takes the egg, about 02:27 | Hits deplete shell HP, about 01:28 | When does the target become reserved? |
| Carry | Egg, RUN overlay and a Drop action | Revealed pet, visible chase cue and Drop action | What exactly does the player own and see? |
| Safe line | Confirmation around 02:35 | Delivery and pen management around 02:14 | When does the server transfer the reward? |
| Home | Place and grow first | Equip or place the animal to earn | When do collection and income start? |

Sources are timestamped descriptions of [Steal's late-game video](https://playsurge.gg/breakdowns/steal-an-egg) and [Break's solo video](https://playsurge.gg/breakdowns/break-and-steal-an-egg). They establish visible outcomes. The implementation and unseen replication behaviour below are original design choices.

In the first loop a carried egg retains a future value, so preview and placement need a persisted hatch state. In the second loop the visible character is the pickup decision. Reveal and claim must be independent transitions to allow preview, despawn and interrupted pickup. Both loops need clear confirmation on crossing safety. Store carry and deposit as distinct states so an inventory menu cannot imply successful ownership prematurely.

Look for states the footage does not demonstrate, such as two players touching the same reward or disconnecting with a carry. Write tests against Plunium's expected outcomes using [[Carry and banking state design]].
