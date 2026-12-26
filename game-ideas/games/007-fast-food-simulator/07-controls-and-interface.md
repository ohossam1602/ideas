# Fast Food Simulator: controls and interface

## Controls

The player walks in first person with mouse and keyboard; since version 0.6.0 (2026-11-21) every action also works with a controller (patch notes). A small white circle in the middle of the screen aims. Whatever is aimed at gets a thin violet outline, a dark label with name and state, and at the lower right one to three hints with a mouse button or key.

| Input | What it does | Seen in |
|---|---|---|
| Mouse | look around, aim | all pictures |
| Left button on loose things | take, put down, squirt, press a machine button, take an ingredient off an open burger, open and close the shop | `037`, `041`, `010`, `004` |
| Left button held | empty oil, end the day at the car | `046`; GamerBlurb guide |
| Right button | take a whole container, box or burger with paper; turn a patty; cancel; go back | `053`, `041`, `035`, `060`, `065` |
| E | the main action of the object: open a box, wrap the burger, set a tray to "Ready" | `053`, `041`; GamerBlurb guide |
| Q | mode against motion sickness: the view stands still and a mouse pointer appears (review of April 2025; the pointer is named in patch notes 0.3.1) | not seen |
| Mouse wheel | turn the thing in the hand before putting it down; zoom in the character editor, scroll order screens | `095`, `030` |
| Escape | menu; pauses only alone and only since 0.3.0 | patch notes |
| Sprint | exists since launch (patch notes); the key was not found | |
| Walking, jumping | the player walks and jumps (players jump into the lorry and wish to jump the counter); the keys were not found (guess: W, A, S, D and Space) | reviews |
| Kneeling or crouching | not found whether the game has it | |
| Voice | voice and text chat in co-op; the voice key was not found | store page |
| T, held | skip the opening tutorial | `098` |
| Controller | full support since 0.6.0; which button does what was not found | patch notes |

No key list and no controller layout were found (looked in patch notes, official site, store page, PCGamingWiki, guides, the reviews and web searches).

**The hidden logic:** left takes one piece, right takes the whole container. "Take" is therefore sometimes left (`035`, `037`) and sometimes right (`041`, `053`). Nobody explains it, and a Korean review calls the split between left, right and E inconsistent and harder to learn than the game (June 2026, own translation).

**One hand.** At first you carried one thing at a time. Since 0.4.0 several pieces of one ingredient fit into the hand; boxes and trays still go one by one.

## The screen while working

| Place | Element | What it tells |
|---|---|---|
| Top right, long dark pill | Popularity bar with a face, level bar, money in green | the face goes from worried over neutral, smiling and laughing to star eyes and sunglasses |
| Below it | clock (12 or 24 hours by language) | stands still at 9:00 before opening and at 21:00 after closing |
| Below that, since 0.6.0 | round map | only outside in the open world (`027`) |
| Centre | aiming circle, label of the object | name, amount, doneness, fullness, temperature |
| Bottom right | key hints | change with every object |
| Left, co-op | names of speaking players | who is talking (`055`) |

The rest of the picture is free. One player with 51.9 hours praises exactly this: apart from the locker editor there is no abstract interface, everything hangs on a real screen in the room (review, June 2026).

**Labels on objects** (read from the pictures):

| Object | Label |
|---|---|
| Patty | top doneness, bottom doneness, melting cheese, in per cent |
| Fryer basket | quantity (120 pieces), doneness; since 0.3.0 also the dirt of the oil |
| Oil | total volume, saturation |
| Soda cup | fullness, drink, ice 0/2, temperature |
| Coffee cup | coffee, milk, temperature |
| Coffee machine | beans and ground coffee per container; the screen shows only two symbols, jug and cup (`074`, `075`) |
| Milk jug | milk, temperature in both scales (`077`) |
| Fries warmer | doneness (`086`) |
| Syrup box | fullness |
| Carton | name, quantity |

## Screens inside the world

- **Till** (`060`): "Customer's Order", small pictures of the parts with numbers, total. Confirm or cancel. The guest's side shows "Welcome! Please order here" (`033`).
- **Receipt:** comes out of the printer after confirming; a number for the table, "DR" plus number for the drive-thru. Looked at, it opens as a card with every part, the total and the time of the order, so the wait can be reckoned (`076`, `088`).
- **Kitchen monitors** (`061`): one card per order with table, time of day, price and all parts. Three to four cards fit. Since 0.5.0 filters per monitor (dine-in or drive-thru, kind of food), saved filters, scrolling without stepping close, better reading from afar, an extra monitor at the fries.
  - **When a card goes:** when the guest has the food in hand. "Ready" on the tray does not remove it (review, May 2025, version 0.4), and there is no "done" mark.
  - **Hiding by hand:** up to version 0.4 a card could be hidden or minimised by hand, screen by screen, and players used that as their own "done" mark (reviews, January to May 2025; on the launch monitors each card has a small arrow beside the table number, `061`). 0.5.0 (June 2025) lists as fixed "Orders getting collapsed while focusing the monitor", and one player says that since then a click no longer closes a card. Whether a separate way to hide cards survived: not found.
- **"Ready Orders" screen** (`006`): since 0.4.0, on the wall beside the counter.
- **Computer** (`065`, `064`): a mock desktop with Market, Management (rights, order types, hiring) and since 0.4.0 a renovation app; buyable wallpapers.
- **Market** (`063`, `064`): cards with picture, group, amount per box and price; locked goods in grey with the needed level; cart with "balance, total, remaining"; since 0.3.0 a panel for orders on the way.
- **Burger label:** click on a wrapped burger and write a number on it; also for online orders since 0.6.2.
- **Yellow notes with "?"** on each machine start short films in English (Famitsu); they can be hidden since 0.4.0.
- **Lobby list** (`066`): name, number of players, ping; day and difficulty since 0.3.0. Language of the host is still missing.
- **End-of-day page:** income, profit, statistics, newly unlocked goods (Nerdy Bird Games, GameRant). No picture of it was found.

## Menus

- **Start:** a main menu with the game's logo (patch 0.6.0). The player picks a save (there are several, numbered; review and developer's post, December 2024), the difficulty and the day length. The start screen does not explain what the difficulty steps do (review, January 2025). No picture or full description of this menu or of the save screen was found.
- **Co-op:** the lobby list (`066`) has the buttons Refresh, Back, Create, Join Private Game and Join. Guests come in through friends, the public list or a password.
- **Escape menu:** pauses only when playing alone, since 0.3.0 (patch notes).
- **Character editor:** at the blue lockers, sliders and the buttons Apply and Leave (`030`, `031`).
- **Hiring:** computer, Management, Hiring; the burger maker already stands there as coming soon (official site). No picture of this screen was found.

## Tutorial

- **Step cards:** a dark card at the upper left names one step with two short hints, a yellow diamond marks the target in the world, and a yellow line says that holding T skips the tutorial (`098`, Portuguese interface). It begins with naming the restaurant, goes on to ordering and preparing food (Nerdy Bird Games) and takes five to ten minutes.
- **After it:** only the yellow notes with "?" and their films; there is no lesson for coffee (TheGamer).

## Saving

- **When:** automatically when a day ends. Walk to the car, hold the left button, read the day's page and click next; the game then says that it has saved (players' thread on Steam, December 2024; GamerBlurb, day-end guide).
- **Not in between:** one can save only before or after a whole shift (review, August 2026); leaving during the day loses that day (point 9 in `09-what-players-disliked.md`).
- **Save slots:** several, numbered. If they don't appear, the developer advises: turn off Steam Cloud for the game, delete the folder `ProjectBakery` under `AppData\Local`, make a new save, turn the cloud on again and choose the local save. This deletes the old saves (developer's post, 2024-12-12).
- **Not found:** a button to save by hand.

## Settings that players name

Width of view 70 to 110; motion blur on or off; frame limiter (V-Sync); mode against motion sickness; picture quality; help for colour blindness; mouse speed; day length; difficulty (also during a running save); collision between players; rights of guests (open the shop, order goods, throw away, touch things); personal ban list. Sources: patch notes, official site, reviews.

One player lists what cured his sickness: V-Sync on, best quality, blur off, view 110, more distance to the monitor. The special mode did nothing for him (Chinese review, October 2025, own translation).

## What is clear

1. The outline plus label plus two or three hints: no manual needed for a single object.
2. Exact numbers instead of vague bars: "100 %" is a promise you can work with.
3. Colour coding of supplies: green can = oil, blue crate = vegetables, brown carton with animal picture and snowflake = frozen meat (`080`, `082`).
4. The ghost: a violet shadow of the thing in your hand shows where it fits and how it will lie (`075`, `095`).
5. The cart that shows the money left after buying, with a minus if it is too little (`073`).

## What confuses or costs time

| Problem | Effect |
|---|---|
| Number only for the object you look at | twelve patties need twelve glances; no bell |
| Monitors hang high | the eyes jump up and down, one cause of motion sickness |
| Three or four orders per monitor, no "done" mark | orders are made twice (review, May 2025); a kitchen worker calls the missing "bump" "downright criminal" (January 2025) |
| No patience shown in the kitchen | guests vanish without warning |
| Complaint appears as text over the guest's head | not visible from the grill |
| Small signs: the tomato symbol, and the tiny word "Berry" that tells two sodas apart | wrong burgers and drinks (German reviews, January and June 2026) |
| Tray number lies in the corner and is covered by food | wrong table (German review, October 2025) |
| Drive-thru, new online orders without a clear message | lost guests |
| Computer window bigger than some screens | one player couldn't order anything and gave the game back (January 2025) |
| Join running games | order screens stayed black until patch 0.6.2 |

## On a phone

What must change, taken from the points above:

- **No walking, no aiming.** Tap the thing itself. The view stands still, so nobody gets sick.
- **Numbers become rings.** A ring around each patty fills up, turns gold, then red; all patties can be read at once.
- **Orders as paper tickets** along the top edge, each with a face for patience; finished parts get a tick by themselves.
- **One finger does one verb:** tap = take or turn, hold = pour, swipe = send to the counter. No difference between piece and container.
- **Thumb zone:** machines in the lower half, reading matter in the upper half.
- Always offer "undo" for the last step.
