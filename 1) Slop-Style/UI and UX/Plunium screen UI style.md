# Plunium screen UI style

**This is the approved look for every Plunium game's screens.** It is measured from the live menus in Steal A Character! (22 December 2026). When another UI note in this vault gives a different look, this page wins. The other notes still hold for behaviour, layout and testing. For the world, use [[Plunium building style]].

![Shop window](Plunium%20style%20references/Shop%20window%20and%20cards.jpg)

## The look in one paragraph

Sharp-cornered, bright and flat. A window has a colourful header with faint studs and three slanted glass streaks, a huge white title with a thick black outline that drops downwards, and a red X. The body is plain dark grey, so the cards supply the colour. Cards and buttons have a near-black outline, a light line just inside it, a two-colour gradient and faint studs. All text is heavy Montserrat in white with a clean black outline.

## Rules that never bend

1. **Sharp corners** on windows, cards and buttons. Only badges and circles are round.
2. **Flat buttons.** No thick bottom lip, no fake 3D side.
3. **One font family:** Montserrat Heavy (ExtraBold for HUD numbers, Bold for small descriptions).
4. **Black outline on text.** No shadow copies. The window title is the only text that is extruded.
5. **Neutral grey body.** Never tint the body or put black glass behind cards.
6. **One look per game.** Do not mix in another UI kit. Layered styles are what made earlier versions look tacky.
7. **Real art.** Shop pictures show the real in-game item with a black outline. No placeholder tiles.
8. **Do not calm the colours down.** A muted version was tried and rejected.

## Exact values

| Piece | Values |
| --- | --- |
| Window | 960 × 560 for shops, 860 × 540 for collections, 540 × 304 for small ones. Header 78 high. |
| Outlines | Window and header 3 px `#141418`, then a 2 px inner line `#56565C`. Mitred joins. |
| Header fill | Left to right: deep, bright at 46%, deep. Studs at 20% opacity, 84 px tile. |
| Glass streaks | Three white bars 52, 84 and 46 px wide, tilted 30°, centred at 60% of the width, 40–65% opaque. |
| Title | 50 px, Title Case, left at 24 px, 5 px black outline, black copy 4 px lower. No icon beside it. |
| Body | `#333337`, studs at 10% opacity, 104 px tile. |
| Button | 3 px dark tint outline (2 px if under 44 high), vertical gradient, 3 px lighter inner line, studs 20–30%. |
| Card | 214 × 330, gradient tilted 65°, 3 px `#0E0E12` outline, 3 px white inner line, soft sunburst behind the art. |
| Card text | Name 27 px with a 4 px outline, rarity 17 px under it, stat 22 px in a black bar at 55% opacity. |
| Section title | `-- Bats --`, 30 px, gradient `#FFE21A` to `#FF9A0A`. |
| HUD numbers | 40 px ExtraBold, 3 px black outline. |

### Button colours (top, bottom, outline)

| Use | Colours |
| --- | --- |
| Buy, claim, confirm, own base | Green `#B4FB12` `#3CEB1E` `#0E2E04` |
| Close, locked, store | Red `#FF1F2B` `#D00010` `#3A0005` |
| Collection, information | Sky `#7FD6FA` `#12A0EA` `#001C2E` |
| Robux | Purple `#F07CFF` `#BE26FF` `#2C0042` |
| Premium, highlight | Yellow `#FFD91F` `#FF9100` `#3A1E00` |
| Cannot afford, equipped | Silver `#C6C6CA` `#929298` `#232327` |
| Tab that is not selected | Grey `#6C6C72` `#4A4A50` `#141416` |

### Header colours by window

Gear shop orange `#FF7700` `#FFB80F`. Index and codes blue `#008DFF` `#4ECDFF`. Quests teal `#008C8C` `#2DD7C8`. Store red. Give each window one colour and keep it.

### Shop card colours (light, deep)

Common `#F6F6F8` `#C2C2C8`, Uncommon `#D2FF8C` `#62EB46`, Rare `#A9D2FF` `#3F7BFF`, Epic `#DDB0FF` `#8F35FF`, Legendary `#FFE98A` `#FF9D17`, Mythical `#FFB0B0` `#F8314A`, Godly `#FFC9F4` `#F04BC9`, Secret `#7C7C8C` `#121218`.

These are for items in shops. Characters in Steal A Character! use their own rarity colours. In a new game, choose one rarity list at the start and use it everywhere.

## The HUD

![HUD](Plunium%20style%20references/HUD%20on%20PC.jpg)

*Captured without the 3D world behind it, so only the interface shows.*

- **Bottom left:** the two main numbers, each with a full-colour sticker icon. Same corner on PC, tablet and phone, 16 px from the edge.
- **Left middle:** two wide navigation buttons with an icon that overlaps the edge.
- **Right middle:** the main "your base" button, then small icon tiles with a label under each.
- **Bottom centre:** the item bar. **Top centre:** one stack of messages. Only one script may place messages there.
- **Scale, never relocate.** Shrink the HUD on small screens. Move something only when it would really overlap.
- Opening any window hides the HUD.

## More examples

![Collection window](Plunium%20style%20references/Collection%20window.jpg)

A grid on the left and the selected item on the right. The selected card gets a lime outline.

![Daily rewards](Plunium%20style%20references/Daily%20rewards%20window.jpg)

The best reward is bigger and is the only rainbow card on the screen.

## Motion

- Hover: scale 1.04. Press: 0.93. Release with a small bounce.
- Only a window's single main action may glow in colour. Buttons over the world get a small, faint dark halo.
- Name tags and titles: normal letter spacing, and the only animation is a gradient sliding across the text.

## Phones

- Design in pixels, then scale the whole window with one `UIScale`. Phones do not go below about 0.72.
- Long windows get **shorter and scroll** instead of shrinking until the text is unreadable.
- Robux prices use the Robux icon, not "R$" text, inside the game.

## Check before saying it is done

1. Take a screenshot in play and put it beside the picture on this page. Compare size, weight, colour and spacing.
2. Try the longest number and the longest name.
3. Check a PC, a tablet and an upright and a sideways phone.
4. Anything glowing, tilted or outlined that is not on this page: remove it.

## Where the working code is

Steal A Character! holds the source modules in `ReplicatedStorage`: `FigStyle` (windows, buttons, cards), `ShopCards` (shop cards and rows) and `StudUI` (the builders). For a new game, copy these modules out of that place and keep the values above. Behaviour notes: [[HUD and menu implementation]], [[Roblox UI components and responsive layout]], [[UI transitions and interaction specifications]].
