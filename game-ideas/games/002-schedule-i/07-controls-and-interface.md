# Schedule I: controls and interface

The interface has one good idea and one bad one. Good: nearly everything is a thing in the world (a phone, a computer, a clipboard, a box on the wall). Bad: the thing that matters most in the late game, giving orders to workers, is the clumsiest of all. Picture names stand in `code`, all in `images/`.

## 1. Platforms and ways to play

| Platform | Since | Input | Notes |
|---|---|---|---|
| Windows PC (Steam) | 2025-03-24 | Keyboard and mouse; gamepad since 0.4.6 (2026-08-01) | Main version. English voices, 8 text languages since 2026-12-24 |
| Steam Deck, Linux | works, at times | Community layouts before 0.4.6, own support since | Players say a Linux version was withdrawn in February 2026 (N508, N528, N533); in May 2026 some Deck owners could not start the game (N642, N647, N669). The patch notes we have don't mention it. Later it could be played on Linux again (N533, who does not say how; N528 names Steam's translation layer Proton) |
| Xbox Series X, Series S, cloud, Windows app | 2026-12-10 | Gamepad | Xbox lists 6 accessibility features without naming them on the page we could read, handheld mode, cloud saves, play between Xbox devices |
| PlayStation, Switch, phones | not released | | Asked for since April 2025; fakes in the PlayStation shop were not by the studio (Gameranx, 2025-04-11) |

Tested gamepads: Xbox, DualSense (PS5), Steam Controller and Steam Deck; others through the Windows standard (Steam news, 2026-08-01).

## 2. Keyboard and mouse

| Key | Does |
|---|---|
| W A S D | Walk; also drives cars and boards |
| Space | Jump; on the board hold to charge a jump; in the body search speeds up the search |
| Shift | Sprint (hold or press once, by setting) |
| Ctrl | Crouch: screen edges go dark, you are harder to see |
| E | Use, talk, open, pick up. Hold near rubbish to sweep up everything around |
| Left mouse | Hit, use, drag in hand tasks; holds the skateboard ride; held with a drink in the hand, drinks it (Gameranx) |
| Right mouse, hold | Pick up furniture; in hand tasks take a handful of pieces at once |
| 1 to 8 | Pockets; 9 clipboard; 0 cash. Before the first worker there is no clipboard and cash is on 9 (`100-investigating-seen-from-a-dumpster.jpg`) |
| Tab | Phone and character page |
| M, T, J | Map, texts, journal directly |
| F | Phone torch |
| V, hold | Look at your own figure from outside |
| Esc | Back, pause, settings |
| Tilde (~) | Cheat console, if switched on |

(Dexerto, 2025-03-31; GamerBlurb, 2025-03-26 and 2025-04-07; hints in the pictures.) All keys can be changed; the game does not warn when a key is used twice (Dexerto). For a long time a changed walking key did not work on boards and in cars (repaired 2025-11-18 and again 2026-08-14).

**There is no key to drop a thing.** You can only drag it into the red "Discard" field at the bottom right while the phone is open, and then it is gone for ever. PC Gamer needed a guide for this and wrote: "it's not clear at all how you drop items" (2025). Dexerto's key table does list "Drop Items: E"; GamerBlurb and PC Gamer say the Discard field is the only way.

## 3. Gamepad (since August 2026)

It took more than half a year: "Every menu and input interaction in the game had to be rebuilt or significantly altered" (Steam news, 2026-08-01). What they built, and why each part is worth remembering:

| Part | What it does |
|---|---|
| Pointer moved by stick | The hand tasks were made for a mouse, so the pad gets a mouse hand |
| Friction | The pointer slows down over things you can grab |
| Magnetism and "lure" | In click-heavy tasks (cutting buds) the pointer jumps to the next bud, so the task is less tiring |
| Slower with load | The pointer slows while you hold something (tuned again in 0.4.8) |
| Shaking | Haptics for hand tasks |
| Button pictures | Own sets for Xbox and DualSense |

A list of buttons: not found (press pages describe only the state before August 2026). Before this update "no controller support" was named as a reason for bad reviews (N463, N542, N664).

**Lesson:** design hand tasks for stick and finger on the first day. Adding it later cost this team months and pushed new content back.

## 3a. Start menu and pause menu

We have no picture of either menu; this is what the sources hold.

| Start menu | Since, source |
|---|---|
| Import and export of saves. P824 says there are four save slots. We think the slot list is here too. | 0.3.5 (Steam news, 2025-05-08); "You can use the export/import buttons in the main menu" (Steam news, 2025-05-22) |
| Community vote panel: choose the next big update, read what each choice means, see the result | votes of June 2025, September 2025 and April 2026 (Steam news) |
| Its own music, later turned down a little | 2024-12-11 (Steam news) |
| Button prompts; a pop-up with information | 2024-12-13 and 0.4.6f12 (Steam news) |
| Settings (also reached with Esc in play) | GamerBlurb's controls guide: "press Escape in-game or from the main menu" |
| A plus button at the top right to invite friends | 2025-01-09 (Steam news) |
| On a new save a box "Skip Prologue" | GamesFuze, 2025-03-30 |

**Pause menu** (Esc): settings, the same plus button for invites, "I'm stuck" to be moved to a free spot (2025-01-05) and the name of your organisation (0.4.6). PC Gamer speaks of exporting the save "from the in-game menu" (2025-08-30); whether that means the start menu or a second button here: not found. Layout and other buttons: not found.

## 4. The screen while playing

Picture to look at: `021-night-screen-with-curfew-lines.jpg`, `051-dealer-app-with-customers.jpg`.

| Place | Shows | Look |
|---|---|---|
| Top middle | Compass strip with N, E, S, W, ticks and markers | Thin, half see-through |
| Below it | Up to two lines: "It is 4AM - go to sleep to progress to tomorrow" (blue), "Police curfew in effect until 5AM" (red) | Text only, no box |
| Top left | Green message symbol with red dot | Small app icon |
| Left middle | List of tasks and orders. Yellow star = mission, green handshake = order with product, amount, place and time left, blue = parcel to fetch | White text without box; time in green |
| Right top | One hint at a time, "Dismiss: Enter" | Dark small box, key word in blue |
| Bottom middle | 8 pockets, a line, clipboard (9; only with workers), cash (green, 0; without the clipboard 9), bank card (blue) | Rounded see-through squares |
| On each item picture | Star for quality top left (blue = middle quality, since the wish "Moderate" has the same blue star in `079`; green, yellow and pink stars are also seen, which step they stand for was not found in words), amount bottom right in yellow, litres or percent for tools | |
| Bottom left | The two or three keys that work now ("Tab Close", "Esc Back", "Shift Quick Move") | Key caps with word |
| Middle | A dot, and "E Pick up" at the object | Text sits on the thing itself |
| During a hunt | The word of the step ("Under arrest", "Wanted") with a bar that empties | |

What is **not** on the screen: health bar (the edges turn red), mini-map, clock (none is to be seen in our pictures; a television shows "7:12 AM Saturday" in `026`). The missing mini-map is a steady wish (N308, N725, P134).

**What to learn:** no frames, no panels, nothing blinks. The town stays the hero. Colours have fixed meanings: green money, blue bank card, yellow mission, green order, red danger and delete.

## 5. The phone

The phone is held in the hand; the world behind goes out of focus but does not stop. Upright for lists, turned sideways for map, contacts and journal. Above it two tabs: "Phone" and "Character".

| App | Layout | Good | Weak |
|---|---|---|---|
| Messages | Chat list; offers as one sentence with product and price in colour; blue answer buttons; for sellers an order form with minus and plus, order limit, debt and item limit (`012`, `089`) | Feels like a real chat, jokes fit in | Long list; delete button only since January 2025, automatic "read" since February 2026 |
| Contacts | Net of round portraits joined by lines on a dark grid; around each face half a ring in five colours (red, orange, grey, blue, green) with a white mark for the trust; lock on unknown people; "DEALER" in blue and "SUPPLIER" in red below special ones; tabs for the six districts, closed ones with a small red lock; on the right trust, habit, standard, three favourite effects, button "Show on map"; at the bottom the bar "Cartel influence in Downtown 100 / 1000" (`079`, `052`) | The whole town as one picture; you see who leads to whom and what the rival holds | Portraits are small; finding the person is left to you |
| Map | Flat, dark houses with names, green, blue water, your dot with direction; a violet circle with portrait for a person's area (`087`) | Clear at a glance | Circle is large, person may be inside a house; "I have to switch to the phone again and again" (N308, translated) |
| Journal | List left, one sentence and part goals right, green button "Show on map" (`097`) | One screen, no scrolling | |
| Products | List of goods, on/off for sale, your price, recipe with hints | One price for everybody, quick | Names of recipes are hard to find in a long list (P282); a name can't be changed later (N722) |
| Deliveries | Shop, goods, building, loading bay; reorder button and arrival notice since 0.4.5 | Reorder saved the late game | Before that, "repeating phone orders without a reorder button" (N148, translated) |
| Dealers | Choose the dealer, cash, cut 20%, stock, buyers 8 of 8 with cross to remove (`051`); since 0.4.3 a drop-down list, district and wishes | Everything about one person on one page | Goods and cash must still be carried by hand; one player wishes for one central place for supplies and pay late in the game (P430) |

Critics differ: "sleek, intuitive smartphone" (Indie Games Devel, 2025-09-22) against "Intuitive isn't the word I'd use to describe Schedule 1, in large part thanks to its odd controls and menus" (PC Gamer, 2025).

## 6. Pockets, bags, character page

- Eight pockets, and nothing makes them more. A skateboard, a watering can, a grabber each take one. PC Gamer: "just how stingy it is with inventory space". The scarcity makes you plan, but from the middle of the game it only makes more walks.
- Stack sizes: 20 for most things, bricks 20, jars 20 (raised step by step in patches).
- Moving things: click = all, right click = choose amount, Shift = quick move to the other window (`086-character-page-with-saucepan-hat.jpg`).
- Character page: the figure stands in the middle of ten squares (jacket, shirt, belt, trousers, shoes, hat, glasses, neck, watch, gloves), a slider turns it. You drag clothes onto the square. The real room is blurred behind.

## 7. Shops and talking

- **One shop window for all shops** (`082`, `063`): tabs at the top, picture grid with name and price in green, "Add to Cart" and a "#" button for an amount, basket with total on the right. Only the colour of the head changes: blue hardware, red-orange night market, green clothes. The counter with cash desk stays visible behind.
- A sign on the counter says "CARD ONLY" with a crossed-out banknote: the rule stands in the world.
- Locked goods show the rank at which they open.
- Weakness: names are cut off ("Packaging Stat..."), the description appears only when the mouse rests on it.
- **Talking** (`005`, `042`, `095`): the person's line hangs in front of the chest, below it numbered answers. Answers that are not possible stay visible in grey with the reason in red ("'Friendly' relationship required", "Customer recently completed a deal", read in `095`). That is excellent teaching. Since 0.4.8 long lists scroll.
- **Story calls** (`074`): dark blurred picture, portrait, name, short text, "Continue".

## 8. Hand tasks and machines

- Step up, press E, the camera glides to a fixed view. The cursor is a small hand.
- The task stands on top as a short order with a counter: "Pour into pot (12%)", "Click and hold over mushrooms to harvest (13/16)", "Pour product into mould (13/20)" (the last one at the brick press, read in a PC Gamer picture that we did not keep).
- State lives on the object: "17% grown", a blue water bar, a drop symbol when dry (a text "needs water" until 0.4.8), a green lamp when a machine runs.
- Machine window: no window at all. The sum hangs in front of the bowl: product (20 pieces) + ingredient (14 pieces) → "Unknown" with a question mark; below it the effects known so far; an orange button "BEGIN"; then you press the green START knob on the machine itself (`047-first-mix-screen.jpg`). The view through the window behind it stays open.
- Invisible things become visible only when needed: heat map while you hold the climate machine (`066`), bin range while you place a bin.

## 9. Building

Take a thing in hand and a white glassy copy appears with floor squares and a blue arrow for its front (`078-placing-a-table-on-the-grid.jpg`). Turn it, click, done. Hold the right mouse button to take it back into a pocket. Wall things snap to walls. Since 0.4.8 even planted pots can be moved. No plan view from above, no copying of a finished row: players rebuild every station and route by hand in each new house.

## 10. The clipboard: the weak spot

Worker orders are given with a clipboard in pocket 9 (`036-clipboard-with-route-arrows.jpg`, `037-clipboard-page-of-a-worker.jpg`).

**How it works:** look at a worker, click; the page has three questions: locker, supplies, work places. Click a line, walk to the thing, click it. Dotted white arrows then show the way between the things. Pots have their own page with seed and additives. Carriers need one route per pair of shelf and machine, five at most.

**Why it is disliked** (about 105 of our 1,000 negative reviews name the workers, their set-up or the supplying that stays with the player):

| Complaint | Proof | Mended? |
|---|---|---|
| "by far the most egregious tool at your disposal" | PC Gamer, 2025 | no |
| Eight lines all named "Grow Tent": you can't tell them apart (`037`) | picture; N413 "i would forget which rack was going where" | Since 0.4.2 you may rename things by hand |
| Every way must be drawn: "Dozen an dozens of routes. And still they end up standing around, not working, and you have no idea why." | N391 | Hints for supplies and routes since 0.4.3 |
| No list of all workers with their state, no reason why somebody stands still | N391, N189 | no |
| Nothing can be copied to the next building | our reading of the guides | no (filters can be copied and pasted since 0.3.6) |

What is good in it: orders are drawn **into the room**, not into a table. Arrow lines on the floor are the clearest picture the game has. The idea is right, the number of clicks is wrong.

## 11. Small interface games

| Game | Screen | Rule |
|---|---|---|
| Body search | Your pockets in a row, the forbidden one marked red, the officer blurred in front (`080`) | Hold the mouse on the goods while the search passes |
| Pickpocket | Five locked squares, arrow runs over a red bar with a green field (`096`) | Stop it in the green |
| Haggling | Offer in dollars, steps of 1, 10, 100, an upright bar "Mick's temper" (`061`) | Ask more, watch the bar |
| Counter-offer | Product, amount, price and a chance | Send or keep |
| Naming a mix | The piece turns above the pot, dice for a new name, pencil for your own (`038`) | Own it |
| Wall drawing | White frame, eight colours, four sizes, undo, clear, percent in the can (`024`) | Draw |
| Laundering (NFO) | Beige computer, bar of 24 hours, list of amounts (`010`) | Put in, wait |

## 12. How the game teaches

1. The uncle rings (later you ring him): story, reason, next step.
2. The mission list says the next step in one line; the shop shows it beside the goods, so nobody has to remember.
3. A one-time hint box at the first use of a tool; short films for picking things up (since 2024-12-13).
4. Tips on the loading screen.
5. What it leaves out: most keys (Dexerto; the first task does say "press Tab", `060-car-showroom-with-curfew-sign.jpg`), dropping things, mixing a mix again (PC Gamer), chaining machines, how to end the deal with the rival family.

One critic names "occasional information overload" (Indie Games Devel). It comes in the middle, when workers, second product line, dealers and laundering all arrive within two evenings.

## 13. Settings, comfort, accessibility

Settings have five tabs: Game, Display, Graphics, Audio, Controls (`090-settings-menu.jpg`); later "Other" for backups and logs.

| Have | Since |
|---|---|
| Size of the interface, now up to 1.5, also for phone and text | 2024-12-13; 1.5 since 2026-08-01 |
| Camera shake while walking can be lowered | 2025-02-02 |
| Motion blur, off by default | 2026-12-24 |
| Sprint: hold or press once; all keys changeable; restore defaults | launch; 2026-08-01 |
| Separate volumes, one only for weather | launch; 2026-03-19 |
| Pause at any moment (in the car, on the phone, while talking), also by itself when the window loses focus; in co-op: not found | 2026-08-01 |
| Metric or imperial | 2025-12-26 |
| Choice of screen | 2025-04-01 |
| "I'm stuck" button | 2025-01 |
| Playable without timed input, camera comfort, adjustable text size, save anytime | listed on the store page (Steam, 2026-12-25) |

**Missing, not found in any source:** colours for colour-blind players (quality stars and trust rings use red, green and blue), subtitles for short shouts, reading aloud, one-hand layout, a mode without curfew siren, difficulty levels.

**Body strain is a real topic here.** "i got carpal tunnel doing the same repetitive movements over and over" (N7). One player got sick within ten minutes in spite of the settings and sent the game back (N301).

## 14. Saving

- Press "Save game" on the box beside the door in any of your rooms (`081-save-button-on-the-wall.jpg`). Only the host can do it.
- Import and export are in the main menu (since 0.3.5; Steam news, 2025-05-22). A copy is made when a save is first loaded on a new version (since 0.4.0; on by default, can be switched off in Settings, Other).
- The game also seems to save by itself when sleep ends a day: players say so (N193, N633, N798), and Gameranx's guide on health speaks of "the automatic save at the beginning of each day". Some sources say there is no autosave (GamesFuze, 2025-03-30; N578). So between two nights only the hand save protects the player.
- "Restarted my pc one time, loaded up my game and my entire save corrupted. 43 hours gone to waste." (N48) About 165 of 1,000 negative reviews tell such stories. For a game of 40 hours nothing in this file is more important.

## 15. What is clumsy, in order of weight

| No. | Problem | Cheap cure for a new game |
|---|---|---|
| 1 | Saves can be lost; between nights saving is by hand | Save by itself every few minutes in three rotating slots, check the file after writing, keep a copy per game day |
| 2 | Worker orders by pointing at every shelf | Workers find the nearest right thing by themselves; the player only draws exceptions |
| 3 | Nobody says why a worker stands still | A thought bubble: empty shelf, no bags, way blocked |
| 4 | No way to drop or hand over a thing | Drop on the floor; in co-op give from hand to hand |
| 5 | Eight pockets for the whole game | A bag that grows with rank, or a hand cart |
| 6 | No mini-map, big search circle | Marker on the compass that grows sharper as you come near |
| 7 | Clicks per piece (20 leaves one by one) | Handful from the second time on; hold to repeat |
| 8 | Names cut off in shops, equal names in lists | Two lines, automatic numbers ("Pot 3, window") |
| 9 | Money on the computer must be moved in person in four shops | One round per week, or a helper |
| 10 | Few keys are explained (the first task says "press Tab", picture `060`, and hint boxes appear once) | First minute shows each key on the thing itself |

## 16. What is worth learning

1. **The phone is the menu.** Nobody has to be told how a chat, a map or a contact list works.
2. **Grey answers with a reason** beat hidden answers.
3. **Rules stand in the world:** a card-only sign, a curfew board, a price on the house.
4. **Text on the object, not in a window.**
5. **One layout for every shop**, one colour for each.
6. **Quiet screen:** no frames, fixed colour meanings.
7. **Hints one at a time,** at the edge, closed by the player.
8. **The world keeps running behind the phone,** which makes texting in the street a small risk.

What this means on a phone screen and on PC is in `11-how-ours-could-be-better.md`.
