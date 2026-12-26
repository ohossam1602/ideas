# Coffee Caravan: gameplay

Sources are given in short form; P and N numbers are Steam reviews in our numbering (see 08). Picture facts were read from the pictures in `images/`.

## 1. The frame: worlds, maps, days

| Level | What it is | Size |
|---|---|---|
| World | Coffee World, Tea World, Ice Cream World. Each world is its own save with its own recipes, machines and coins | 3 |
| Map ("run") | A branching way from a start point at the bottom to the Extreme Day at the top. New random way each time | 3 maps per world, one for each caravan size S, M, L |
| Day ("node") | One stop on the map. Every stop counts as a day, also shops and treasures | 15 per map; the Extreme Day is always day 15 |

**How long is a day?** The first day takes about a minute and a half (chapter marks of a demo video, 2024-03-06). Five minutes are enough for "a quick couple of rounds" (P1149). Every guest more makes the day longer, not fuller: with over twenty billboards one day lasted more than 20 minutes (N33). A beginner needed 50 minutes to reach the Extreme Day (P658). How many seconds a guest waits was not found.

After the third map the same map comes again without end and without getting harder (P112, P894, N105). Tea and Ice Cream open together when all 14 coffee recipes have been bought; both show "0/14" until then.

## 2. The map

Pictures: `016-map-start-coffee-world.jpg`, `017-map-middle-with-quality-line.jpg`, `019-map-extreme-day-six-recipes.jpg`.

You can look at the whole way in advance: a start point with a cup, dashed lines, round symbols, a small legend at the left, and a line across the map with the words "Recommended café quality" and two stars. The legend names shop, treasure, easy customers, hard customers and unknown; start and Extreme Day are not in it (`016-map-start-coffee-world.jpg`). Stops already passed are teal, the ones you can choose now are orange, the rest are light brown. You move one step at a time and choose at each fork, usually between two or three ways.

| Stop | Symbol | What happens |
|---|---|---|
| Easy customers | One person | A working day with few guests. A player counted 5 as the base (P1231) |
| Hard customers | Three persons | A working day with more guests, closer together (7 in the same count) |
| Shop | Basket | The only place to buy recipes, machines, decorations |
| Treasure | Shining gem | Choose one of three gifts: a machine, dishes or 45 coins |
| Unknown | Question mark | A normal day, a free shop, a free gift as at a treasure, a new kind of guest, or an effect for the rest of this map |
| Extreme Day | Faces with sunglasses | The final test, day 15. Needs a minimum of 2 recipes (map S), 4 (map M), 6 (map L) in the menu (P937; the map screen shows 2 in `018-map-extreme-day-two-recipes.jpg` and 6 in `019-map-extreme-day-six-recipes.jpg`) |

**Effects of the road** last until the end of the map and stand as orange circles at the left edge. Seen so far: guests +10%, guests −10%, guests pay +10%, patience −10%, patience up, speed of all work +10%, eating and drinking speed −20% (pictures; P3; Bonus Action, 2026-04-25). Two more symbols stand on pictures without words: footprints (walking speed, a guess; `044`) and a sun (meaning not found; `076`).

**Is the route a real choice?** At the start yes: shops and gifts decide whether you get a second table in time. Later no: experienced players find that a customer day always pays more than a treasure, so they take the way with most guests (P365, 09-9).

## 3. Before opening: the setup

This part has no clock. Pictures: `027-select-recipes-cafe-quality.jpg`, `037-setup-with-truck-and-grid.jpg`, `040-coffee-large-setup-effects.jpg`, `048-tea-large-pink-setup-grid.jpg`, `072-extreme-day-setup-english-drinking-effect.jpg`.

1. **Choose caravan size and recipes.** A window shows all recipes you own, with stars. Every tick changes three numbers at once:

| Example from pictures | Café quality | Guests today | Coins per cup |
|---|---|---|---|
| Only Drip Coffee, map S | 1 star | 5 or 6 | 1.00x |
| Only Cappuccino, map S | 2 stars | 6 (with the +10% effect) | 1.25x |
| Earl Grey and Bubble Tea, map S | 2 stars | 7 | 1.29x |
| Extreme Day, map S, mixed menu | 2.5 stars | 15 | 1.48x |
| Coffee, map L, strong menu | 3.5 stars | 5 | 1.63x |
| Extreme Day, map L | 3.5 stars | 14 | 1.70x |
| All 15 tea recipes, Extreme Day | 3 stars plus 1 extra | 12 | 2.23x |
| All 14 coffee recipes, map L (`073-setup-fourteen-coffee-recipes-quality.jpg`) | 3 stars plus 1 extra | 4 | 2.23x |

   So the rule is: **better or more recipes raise the coins per cup and lower the number of guests.** Many players find this turned the wrong way: whoever dares more gets a calmer day (P104, P120, P433).

2. **Unpack the truck.** All machines you own stand on a flatbed trailer to the left (4 by 8 squares in caravan S). You carry each piece by walking: pick up, turn, put down. Orange squares show the grid while you carry. Everything may stand inside the caravan or outside on the square; only the grid counts. Each piece takes one square and works from the side it faces.
3. **Look for the "!" marks.** Every device that one of the chosen recipes needs carries an exclamation mark, so nothing is forgotten.
4. **Practise** (light bulb tile, "Practice mode"): try the layout with the chosen recipes at no risk. A comment under the Steam achievement guide says even the queue of eight guests (Still Standstill) can be reached here, so guests seem to come (a player's word, seen on no picture).
5. **Throw away** (bin tile): there is no selling. Doubles of basic machines pile up because every new recipe delivers its equipment free, also when you already own the better version (N86, P370).
6. **Start the day.** From now on nothing can be moved.

The layout stays from day to day on the same map. When the caravan grows, everything is back on the truck (P120, P750). Since version 1.3 (2024-11-08) shortcuts can send many things to and from the truck at once.

## 4. The working day

Pictures: `036-small-caravan-light-blue-in-play.jpg`, `039-coffee-large-lavender-blue-ground.jpg`, `051-tea-large-all-tea-sacks.jpg`; recipe cards: `011-recipe-card-drip-coffee.jpg`, `012-recipe-card-caramel-latte.jpg`.

### What the player does
Walk, take, put, hold a key while a machine is worked by hand (grinding, washing), wait. The figure holds only one thing at a time: a cup, a pot or a scoop. The one exception: ingredients for the same machine can be carried two or three at a time, for example milk and vanilla for the ice cream machine, or sugar, flour and egg for dough (P577).

### A cup from start to end (Drip Coffee)
1. Take beans from the sack.
2. Put them in the grinder and hold the key until ground.
3. Carry the ground coffee to the coffee maker.
4. Take the pot, fill it with water at the sink, put it back.
5. Wait. One pot gives five cups; the number stands on the pot.
6. Take a clean cup, pour, carry it to the guest.
7. The guest drinks; coins fly up.
8. Take the used cup, wash it at the sink, hang it back.

The recipe card says: 1 star, 10 seconds of work, 6 coins, 4 steps. At the other end stands the Caramel Latte: 3 stars, 23 seconds, 18 coins, 10 steps, 8 devices (Game*Spark pictures, 2024-05-29).

### Rules of the workshop
- Small bubbles over a machine show what it still needs (bean, water drop, cup). A hand symbol means "ready". A dial shows progress.
- Drinks want different vessels: small cup, large cup, glass, tea cup, bubble tea cup, sundae glass. Two vessels at the start are the real bottleneck.
- Cups hang white on their post and take the colour of the drink when it is finished (orange for Americano, turquoise for Cappuccino). One kind of cup serves many drinks.
- Drinks never cool and ice cream never melts, so you can prepare in advance and leave cups on a free top (N71, P612, P694).
- A wrong drink does not end anything. The guest does not take it; time is lost. It can be kept for the next one (P694).
- Dirty cups cannot be put on the ground (P104). A Dirty Cups Rack (30 coins) holds four of them and is worth much on the Extreme Day (P116).
- Work at a machine stops when you turn to another one, and does not go on by itself (P365).
- Since version 1.2.0 a full cup can be swapped with the used one on the table.
- No cleaning of floors, no stock to order: beans, milk and sugar never run out.
- No fire, no accidents, no physics. Nothing falls, breaks or spills. The only bodily obstacle is lack of space, and dogs that walk through.

### Ice cream is different
Popsicles and cones need no washing. Guests may also stand in line at a striped cart and be served over the counter instead of at a table (P860; Steam news, 2024-11-13). This makes the start easier, while cookies, waffles and sundaes bring the longest chains of the game.

## 5. The guests

| Phase | What the guest does | What the player sees |
|---|---|---|
| Arrives | Walks in from the right edge, one after the other with even gaps | Figure walks to the rope |
| Queues | Waits behind the rope until a seat is free (`076-queue-of-eight-guests.jpg`) | Ring over the head with a chair symbol, starts teal, turns orange |
| Sits | Takes a free chair; every table has one | New ring with the drink; card at the top left with name and steps |
| Is served | Drinks or eats for a while | Ring disappears |
| Leaves | Pays, walks away, leaves the cup | Coins pop up, cup stands on the table |
| Loses patience | The day and the map are over | Failure screen with a spilled cup |

**What they notice:** only time. They do not judge taste, beauty, cleanliness or friendliness, do not talk to each other, never come in pairs, and never complain about a wrong cup. Decorations change their patience by percentages, not by liking.

**How they react:** the ring is the whole reaction. There is no praise for speed and no tip (N42).

**Types** (looks in 05): Dog Person slow and patient; Businessperson fast and impatient; Senior slow and patient; Wealthy Person passes the queue, impatient, pays more; Child fast, impatient, pays less; Tourist passes the queue; Bamboo Farmer in Tea World. New types are unlocked at question marks and then stay. Several players say that after a while they no longer notice the types, because the answer is always the same: serve quickly (P120, P365).

**Calling guests: the Customer Bell.** An object that is bought and stands in the world like a machine: a bell hanging from a wooden post. A teal one stands beside the fountain in `053-tea-long-queue-from-above.jpg`, a blue one in the title scene behind the window in `071-save-slots-and-weekly-challenge.jpg` (our reading of the pictures). Its price was not found; the shop guide of 2024-12-27 does not list it.
- **Effect:** the makers write that it "lets you call in more customers instantly and helps fill the line quickly" (Steam discussion, 2025-06-08). Nothing extra is paid for calling early (P1105).
- **Uses:** to shorten slow days (N105); to save time in the weekly challenge, where the makers name it too (2025-09-25); to fill the queue for the achievement Still Standstill.
- **Limit and risk:** no limit was found; a comment under the achievement guide says "you can just spam the bell". A player warns that ringing too often, "especially in day 8" of a challenge, makes the line so long that a guest runs out of patience (Steam discussion, 2026-02-05).
- **Key or button that rings it: not found** (patch notes, store page, guides, forum, press, reviews). Guess: the key for taking things, while facing the bell.

## 6. The Extreme Day

Pictures: `061-extreme-day-crowned-guest-bodyguards.jpg`, `062-extreme-day-tea-crown-from-behind.jpg`, `064-ice-cream-extreme-day-many-stations.jpg`.

- Day 15, dark red ground, fire bowls, bunting. 12 to 15 guests instead of 5 to 7.
- One guest with a crown and two bodyguards takes a seat and orders **one drink after another**. The used cup must be taken away before the next order counts (P120). With dirty cups piling up, the sink is the usual cause of defeat (P116).
- **Victory:** on the first map the screen says "New caravan unlocked!" and gives caravan M (`067-new-caravan-unlocked.jpg`). On the second it gives caravan L plus 400 coins (`069-win-screen-caravan-l-and-400-coins.jpg`). After the third it says "You are now a true master barista" and gives a crown to wear (`070-true-master-barista-crown.jpg`).
- One Korean player suggests a better goal: "earn this much" instead of "serve this many", because an easy menu has no disadvantage (P1160).

## 7. Winning, losing, difficulty

Pictures: `035-failure-screen.jpg`, `028-difficulty-window.jpg`, `067-new-caravan-unlocked.jpg`.

| Situation | Result |
|---|---|
| All guests served before their patience ends | Day done, coins counted, one step on |
| One guest at a table **or in the queue** loses patience | Back to day 1 of this map. Lost: coins, way, effects. Kept: recipes, machines, decorations, guest types |
| The same with the restart switched off | The day counts as over, the journey goes on, even if nobody was served (N72) |
| Quitting to the menu before the failure | The day starts again without loss (P257, P728) |

| Level | Patience | Other effects |
|---|---|---|
| Cozy | Twice as long | None known |
| Normal | Standard; meant by the makers as the right one (P860) | None |
| Hard | No number found | Decorations lose their effect (N71, P339). The gaps between guests feel the same as before (N42). Bonus Action writes that recipes become "a bit more complex"; no player confirms it |

Level and restart can be changed at any time in the pause menu, also in an old save (Steam news, 2024-05-29). Exact numbers for Hard were not found.

**The hidden difficulty:** how many recipes, which recipes, how many tables, how many decorations. A player who wants peace opens one table and sells one drink. A player who wants storm opens six tables and places twenty billboards.

## 8. Tools and their growth

Three directions of upgrade, bought in shops (Bonus Action, 2026-04-25): **automatic** (works without holding the key), **larger** (more servings or cups at once), **turbo** (faster). Some machines have two of them. All machines and prices are in 02 and 03.

**What to buy first:** no source gives a full order. Famitsu (2026-07-25) advises buying the automatic version of a grinder you use often, stopping at shops regularly to improve the equipment and, in the Tea World, getting a large kettle. Game*Spark's reporter (2024-05-29) had the impression that appliances and upgrades help more than new recipes, and nearly cried with joy when the dishwasher took several cups at once. One Korean player's tip is to put out two tables (P1112).

## 9. The first 15 minutes, step by step

Pictures of these steps in order: `004-title-menu-ice-cream-theme.jpg`, `008-choose-world-two-locked.jpg`, `010-choose-first-recipe.jpg`, `013-tutorial-americano-checklist.jpg`, `016-map-start-coffee-world.jpg`, `032-first-setup-marks-on-truck.jpg`, `033-first-day-setup-english.jpg`, `034-first-day-queue-at-night.jpg`. Times in brackets come from the chapter marks of a demo video listed by Adventures in Indie Gaming (2024-03-06), so they are only a rough guide.

1. **Title screen.** New game, character, settings. Whoever wants an own figure must choose "Character customization" first; the game does not ask for it (Bonus Action).
2. **Choose world and level.** Coffee is open, Tea and Ice Cream show a lock. Cozy, Normal or Hard, plus the box for the restart.
3. **Choose the first recipe:** Drip Coffee ("easy start", 6 coins) or Espresso ("hard start", 8 coins).
4. **Recipe card and tutorial (0:50).** On an empty floor you make one cup with a list of tick boxes at the right.
5. **The map (1:35).** The first stop is an easy day.
6. **First setup (2:00).** On the truck: sink, hand grinder, coffee maker, bean sack, two cups, one table, bin, one empty top. All needed things carry the "!".
7. **First guest (2:55).** Five guests and 0 coins in 2024; a later English picture shows six guests and 20 coins. Most people walk too far and learn that beans, grinder and maker belong side by side.
8. **End of the first day (about 4:30).** Around 30 coins. A first treasure or question mark follows.
9. **Second pot (6:40).** With more guests the pot runs empty in the middle of the day. First lesson in preparing ahead.
10. **First shop (6:50).** Coins are enough for one or two things: a table (60), more cups, a decoration (40 to 65).
11. **First failure (about 8:50 to 9:40).** "I didn't set up correctly", back to day 1, but with the new things. The game now feels like a series of attempts.
12. **Second attempt** with a better layout. In the video the first automatic grinder arrives at 16:45. That is the first great relief: a whole step disappears.

## 10. How the game teaches itself
- One recipe, one practice lesson, always repeatable from the recipe book and from the pause menu.
- The "!" marks and bubbles say what is missing without words.
- Mistakes in the layout punish mildly on easy days, so people find the short ways by themselves.
- **Gaps:** whether a lesson can be opened in the middle of a day is disputed (N42 says it cannot; P257 says the recipe list opens it at any time). It sticks when steps are done in another order (P189). It shows keyboard keys even with a controller in the hand (Bonus Action). Single players report learning late that the order cards at the top exist (P308), what "5 servings" means (P1077) or that a new world needs a new save (P934). The Customer Bell is not explained either: "I didn't even know it has any effect; it's not described in the store." (a player, Steam discussion, 2026-01-03).

## 11. Tension, laughter, satisfaction

| Feeling | Where it comes from | Example |
|---|---|---|
| Tension | Several rings turn orange at once while the pot is empty | Three guests, one clean cup, the sink full |
| Tension | The value of the way behind you | Day 14 done, one mistake costs everything |
| Laughter | Soft world, hard labour | "this game is very relaxing but i cant relax" (P718) |
| Laughter | Achievements that reward nonsense | A day without a single guest served |
| Satisfaction | One turn of the body serves three machines | "obsessively trying to maximise the efficiency" (P820) |
| Satisfaction | A machine takes over a chore for ever | Automatic grinder, dishwasher |
| Satisfaction | Knowing a recipe by heart | "I got so fast I was waiting for customers" (P871), which is also the point where boredom starts |

## 12. Other modes
- **Practice mode:** free trying of the whole layout before the day, at no risk (P103). The single recipe lesson is a different thing: an empty stage without guests.
- **Weekly challenge** (since 1.4, 2025-05-28): one fixed recipe and layout per week, all play the same; the fastest time counts on a world leaderboard. The title screen shows a box for it with a countdown and the buttons Play and Results (`071-save-slots-and-weekly-challenge.jpg`). Some machines are locked in place. Seconds decide (P1180). No lasting reward (P1018).
- **Streaming** (since 1.3.2, 2025-01-17): viewers on Twitch can appear in the game and trigger effects. With the separate service Crowd Control viewers **pay money** for effects such as "Retro Vision", "Hello There", "Cozy Blossom" or "Custom Customer"; 13 effects in all. **Paying to disturb a player is not for ours.** Clean replacement: viewers vote for free on the next drink of the day.
- **Multiplayer:** none (see 00 and 09-4).
- **Endless mode, free mode:** none; often asked for.
