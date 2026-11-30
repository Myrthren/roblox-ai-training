# Economy and pacing worksheet

## Prototype one closed loop

Track outward travel, interaction, decision, return and management in actual seconds. Record successful deposits and failed runs over at least ten test runs before tuning by a single outlier. Keep separate rows for routes and player stat combinations. See [[Progression reference studies]] and the [Break guidance on testing upgrades on the same route](https://breakstealegg.wiki/pickaxes/).

| Example parameter | Starting value |
| --- | ---: |
| Outward travel | 10 s |
| Breaking or interaction | 9 s |
| Reveal and decision | 2 s |
| Return | 12 s |
| Deposit and reorient | 5 s |
| Successful deposits | 8 out of 10 |

A run averages 38 s per attempt. At 80% success that is about 47.5 s per successful deposit, assuming failed attempts take as long as successful attempts. Use measured lost-run time when it differs. Cutting break time from 9 s to 3 s drops that estimate to 40 s, while reducing return time by 5 s **and** raising success to 90% yields about 36.7 s. These are original examples of why the best upgrade depends on the current bottleneck.

Estimate time to a cash upgrade from available cash, passive earnings of placed items and earned cash over the next expected runs. If a starter costs 90 cash and the current balance is 30 at +2/s, waiting alone takes 30 s. Ask whether an active run in that window can improve it. Tune spacing, income and costs until a player can often afford their next meaningful choice after a successful run. Schedule periodic tests on a fresh profile with no Robux, boosts or developer grants.

Log practical metrics: time to first deposit, time to first upgrade, first chase loss, successful deposits by zone, percentage of earnings from the top slot, and whether caps or idle earnings alter the next decision. Never infer causation between source screenshots and retention. Use observed behaviour from Plunium tests to revise the worksheet.
