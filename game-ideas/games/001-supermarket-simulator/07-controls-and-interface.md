# Supermarket Simulator: Controls and interface

Key names are read from the hint boxes in the pictures; where a key could not be seen, it says so. Codes such as N703 or P431 are review numbers.

## The idea behind the controls

One hand, one view, one point. The player looks through the eyes of the shop owner; a small white dot in the middle of the screen is the "finger". What the dot touches gets a **bright green outline**, and a **hint box** at the edge lists what can be done with it right now. The same two mouse buttons do almost everything: left gives, right takes back.

| What works well | What does not |
|---|---|
| no list of commands to learn; the screen always shows the valid keys | the keys themselves are odd: "put down box" is G (N586, N620), throw is R |
| **hold** the button and item after item flies into the shelf | running means holding Shift for hours (N703, N726) |
| the same picture language on mouse and gamepad | no crouching, so low shelves are hard to see (N1062, P957) |

## Keyboard and mouse (PC, Mac)

| Action | Input | Seen in |
|---|---|---|
| Look, aim | mouse | |
| Walk | W A S D (guess: the usual keys; not named in the sources, one player with another key layout had to change his keyboard language, N563) | |
| Run | hold Shift | N703 |
| Jump | possible (Steam news, 2026-04-06); key not found | |
| Put goods on the shelf, scan, take money, use a thing | left mouse button, hold for many | `005-place-sugar-from-box.jpg`, `013-checkout-whole-working-place.jpg` |
| Take goods back into the box, take from the shelf | right mouse button | `005-place-sugar-from-box.jpg` |
| Put box down / throw box / open or close box | G / R / C | `005-place-sugar-from-box.jpg` |
| Move furniture | hold the mouse button on it | `037-loudspeaker-and-desktop.jpg` |
| Place furniture / turn / pack into a box | left button / mouse wheel / C | `036-sign-naming-window.jpg`, `035-build-mode-green-ghost.jpg` |
| Sell packed furniture | hold F (since 2024-03-13) | Steam news |
| Close the till / leave it | E / Esc | `013-checkout-whole-working-place.jpg` |
| Confirm cash / confirm card | Space / Enter (two different keys; N583 calls that clumsy) | N583 |
| Type the card sum | number keys (since 2024-03-13) or clicks on the terminal | Steam news, P488 |
| Tablet: add / remove / five at once / buy | left / right / Shift / E | `033-tablet-order-late.jpg` |
| Tool wheel (tablet, crate, mop, sponge, bat ...) | hold Tab | `033-tablet-order-late.jpg`, `081-thrown-goods-shocked-customers.jpg` |
| Online orders, list | T | `089-clothes-racks-pack.jpg` |
| Online order: turn page / cancel / hand over / empty bag | Q and E / hold F / left / hold R | `076-online-order-handover.jpg` |
| Vehicle: accelerate / brake / handbrake / set upright / get off | W / S / Space / R / F | `098-scooter-rider-view.jpg` (hint box in Turkish) |
| Map (one cannot walk while it is open) | M | `084-wall-of-boxes-idle-helpers.jpg`, player's guide |
| End the day | Enter, after 9 pm; a hint line at the bottom says so | `099-press-enter-to-end-day.jpg` (in French) |
| Quick save | F5 (since 2026-04-21) | Steam news |

- **Own key choice** came only on 20 May 2026, 27 months after the start of early access, and only for keyboard and mouse (Steam news). Before that it was one of the most bitter small complaints: a player with another keyboard was told to buy a new one (N563).
- **Hold instead of click** was there from the first diary of the studio (10 November 2023): "holding down mouse buttons instead of clicking each time". We judge it the most important control idea of the game.

## Gamepad

| Action | Button (Xbox names) |
|---|---|
| Place / take | A / B |
| Throw / put down | Y / left trigger |
| Open or close the box | up on the cross |
| At the till: close it / leave | Y / B |

Source: `087-gamepad-fill-fridge.jpg` (v0.2.1) and `009-cash-customer-at-till.jpg` (v1.0.2). Full gamepad support came on 20 August 2024 (Steam news); vibration on 20 July 2026; buttons cannot be changed (20 May 2026: "due to technical limitations"). Steam Deck: broken by the big city update of March 2025, repaired within days, "Verified" since 12 October 2026 (Steam news); one player still reports crashes there in December 2026 (N1085). The menus were made for a mouse first: many patches of 2026 repair gamepad faults in them (Steam news).

**Consoles:** Xbox Series (8 October 2025), PS5 and Switch 2 (12 November 2026). The press calls the menus "clunky" on the pad (Complete Xbox, 2025-10-14). Touch control: none, there is no official phone version.

## What is on the screen while playing

| Place | Element | Picture |
|---|---|---|
| top right | shop level with progress bar, money (cents drawn much smaller), clock | most pictures (for example not `011-early-shop-morning-sun.jpg` or `080-night-street-fog.jpg`) |
| under it | a drop: how dirty the shop is | `021-market-app-late.jpg` |
| top left | current task with counter ("Perform checkouts 11/25") | `009-cash-customer-at-till.jpg` |
| top left, short | yellow "!" with a line: "A customer is waiting for checkout" | `043-locked-inner-door.jpg` |
| left or right edge | hint box with keys | `005-place-sugar-from-box.jpg` |
| right edge | paper bag with the number of open online orders | `093-electronics-shelf-bakery-corner.jpg` |
| bottom left | round small map with own arrow, shop and petrol station; only outdoors | `084-wall-of-boxes-idle-helpers.jpg`, `101-shop-from-across-the-street.jpg` |
| bottom right, driving | speed, gear, fuel bar | `077-driving-with-fuel-gauge.jpg`, `098-scooter-rider-view.jpg` |
| above people | speech line; thief sign; yellow triangle = needs help; green clock ring = helper is boosted | `063-janitor-mopping.jpg`, `064-thief-with-warning-icon.jpg`, `083-busy-red-shop-warnings.jpg`, `069-cashiers-with-boost.jpg` |
| on the shelf | yellow label: number left, small picture, price; green when on sale | `090-peg-boards-electronics.jpg` |
| on shelves and racks | while a box is in the hands, places that already hold that item light up: shelf labels for an open box, storage labels for a closed one (Product Locator, since 2026-06-04) | Steam news, P810 |
| bottom right | version number, always | most pictures (for example not `011-early-shop-morning-sun.jpg` or `080-night-street-fog.jpg`) |

**The best idea of the whole interface is the shelf label.** It is a real thing in the shop and at the same time a display: number of pieces, picture, price, click point for the price, target of the tablet, order for the restocker. When a place is empty, the label stays and shows 0, so everybody knows what belongs there.

## The shop computer

A real monitor on a real desk. The player sits down and works on a small desktop with a start bar and the real date. New systems simply become new icons:

| Program | Since | What it does | Picture |
|---|---|---|---|
| Market | start | pages Products, Furnitures, Paints, Floor, Tools, Vehicles; cards with own stock, pieces per box, unit price, amount, "Add To Cart"; search and two filters (display type, category) | `020-market-app-start.jpg`, `021-market-app-late.jpg` |
| Management | start | pages Licenses, Bills, Growth, Hiring, Storage, Customization | `024-licence-cards.jpg`, `025-storage-locked.jpg`, `026-hiring-bakers-helpers.jpg` |
| Bank | start | Loans, Payments (interest: not for ours) | `030-bank-loans.jpg` |
| Music Player | 2024-08-20 | plays the tracks | `037-loudspeaker-and-desktop.jpg` |
| Pricing | 2024-10-04 | table: old cost, last change, cost now, average cost, market price, own price, discount, profit | `031-pricing-app-late.jpg` |
| Vending Machine | paid pack, 2026-03-06 | stock and income of each machine, way on the map | `038-vending-machine-app.jpg` |
| Hiring page, new (the preview picture calls it Human Resources) | announced 2026-08-20, in the game since 2026-09-28 | hiring, level, boost, names of helpers | `028-human-resources-app.jpg` |

- **Strength:** no abstract menu; walking to the desk is part of the job, and the desk itself can be put anywhere, even into the store room.
- **Weakness:** 186 goods in one long list. Until October 2024 the page did not even show the own stock, so players ran back and forth with paper and pen (N200, N810). Filters, stock numbers and lists got better only in June and August 2026.
- **What is still missing:** a shopping list, automatic reordering, an overview of what will run out tomorrow, statistics over several days (N1024, P750).

## The tablet

From the third product licence the player can buy a tablet with a scanner (added 2024-10-04). He walks along the shelves, aims at a label and sees box size, own stock and price; a click puts a box into the order (`032-tablet-order-first.jpg`, `033-tablet-order-late.jpg`). It joins two walks into one, and players praise it among the comfort tools (08-11).

## How the game teaches

1. **One sentence at a time** in the task box, a yellow "!" over the thing to use, a green outline when the player looks at it (`001-first-screen-computer.jpg`).
2. **By doing:** order, carry, fill, throw the empty box away, set the price, turn the sign, serve 25 customers (`004-tutorial-stock-shelf.jpg`, `006-tutorial-set-price.jpg`).
3. **Later tasks** pull the player to new systems: "Purchase a new section", "Buy a Tablet from market", "Purchase a paint from market and paint walls 0/8", cleaning, first thief, first fruit. (The tablet task was read from a candidate picture that is not among the 100.)
4. Finished tutorials are not shown again in a new game (since 2024-11-04), although some players still had to repeat them (N620).

**Gaps:** weighing fruit was hardly explained; a shop without a scale fills with customers who never pay (N565, P402). Online orders start "out of nowhere" (N926). Nobody tells that goods can be bought in town (N948), although they cost about half there (N636, P867) and can be fetched from the first day (a player's guide; 01, section 4). Nobody tells what a piece of furniture is good for (P762).

## Settings and accessibility

| Setting | State |
|---|---|
| Field of view | 50 to 120 (PCGamingWiki, 2026-12-25), since 2024-04-01 |
| Mouse speed 0.10 to 1.00, inverted mouse | since 2024-04-01 |
| Graphics: detailed page, FXAA and SMAA, picture rate limit, VSync, ultra-wide | 2024-10-04 and 2025-06-19 |
| Sound volumes, run in background | 2024-10-04 |
| Crosshair can be changed | patch 1.1.2 (2025-10-09) repaired the crosshair choice |
| **Switch off thieves** | since their first day, 2025-01-17 |
| **Switch off online orders and wholesale offers** | 2026-08-20 |
| Licences on or off, so that goods vanish from the lists | 2026-06-04 |
| **Large-text layout** ("Readability Mode"), chosen per page | 2026-08-20 |
| Grid and snapping for furniture, free grid size | 2026-07-20 |
| Key choice (keyboard and mouse) | 2026-05-20 |
| Vibration strength | 2026-07-20 |
| Languages | 20 on Steam |

**Not found** (looked in patch notes, stores, reviews): colour-blind mode, one-hand mode, subtitles as an option, run by one tap (asked for in N569, N703, N726), larger dot.

- PlayStation lists seven aids: volume controls, 3D sound, stick sensitivity, control reminders, tutorial reminders, pausing, saving by hand (PS Store, 2026-12-25).
- **Small print** was a common interface complaint (09-14): price cents, screens of the till, computer lists. "The font is truly hard to read for people of normal sight" (N194). The large layout came two and a half years after the start and was thanked at once (P862).

## Saving

| Fact | Source |
|---|---|
| Save after every day by itself, plus a save button and backups | Steam news, 2024-03-29 |
| Cloud saves | same |
| Only one shop at first; "New Game" stood above "Continue" and wiped it; a safeguard came later (told in an undated addition to P166) | N237, P166, P278 |
| Three places for saves since the co-op update; one player of 24 December 2026 could keep only one | P570, 2025-10-12, N703; N1097 |
| Lost or damaged saves again in October 2025 and March 2026 | 09-7 |
| Bankruptcy deleted the save in 2024; since 2024-11-04 a rescue loan bridges some cases, but shops were still lost for good in 2026 (01, section 15) | N188, Steam news; N917, N1037, N1097 |

## Comfort and clumsiness

- **Dizziness:** some players get sick from the narrow view, fast turning and running (16 complaints; 09-16). Help they give each other: low mouse speed and little running (P163).
- **Doors, trunks, narrow aisles:** the big box in the hands blocks the view.
- **Fine work with a coarse hand:** without snapping, straight rows needed patience until July 2026.
- **Too many confirmations of the same thing:** price windows, card terminal by click, bills by hand every day (P365 wants automatic payment).
- **Driving** feels stiff: first person with strange view, slow turning, no return of the camera (N687). A stuck car is freed by holding the left button (P957).

## What to keep and what to change in ours

**Keep:** green outline, hold to fill, label as display, computer as a real thing, hint box that shows only what is possible now, switches for features one does not like.

**Change:**
- all text large from the first day, with a slider;
- run by one tap; crouch or a camera that lowers itself in front of a low shelf;
- the same button confirms everything;
- "New Game" can never destroy a shop;
- a list *Tomorrow you will need* that orders with one tap;
- every new system starts with a one-minute scene, never "out of nowhere".
