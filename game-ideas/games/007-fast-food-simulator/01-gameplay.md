# Fast Food Simulator: gameplay

Sources in brackets: "patch notes" and "Steam" are the developer's own words; "guide" means GamerBlurb, GameRant, TheGamer, KosGames or a Steam guide; "review" is a player's text; "seen" is read off a picture in `images/`. Numbers come from version 0.1 to 0.7 and may have moved a little between versions.

## Goal, winning, losing

- **Goal:** keep guests happy, earn experience, reach the next level, unlock the next ingredient. There is no final goal and no ending.
- **Winning a day:** the page at the end shows income, profit and popularity. A good day is one without guests who walked out.
- **Losing:** hardly possible. A bad day brings less money and popularity. No rule for bankruptcy or a "game over" was found in 2,031 reviews, the guides and the patch notes. The worst loss is stock that vanishes overnight.
- **Popularity** grows with quick, correct, warm orders and falls with waiting, mistakes and burnt food. More popularity and a higher level bring more guests (GameRant; Famitsu).

## The day

| Phase | Clock | What happens |
|---|---|---|
| Preparing | stands still at 9:00 | order goods, unload the lorry, grill patties, lay out buns, hand out jobs. No time limit |
| Opening | the neon sign on the door is switched to OPEN | the clock starts, guests come |
| Service | 9:00 to 21:00 | 8 to 15 real minutes, chosen by the host; before version 0.3.0 the longest day was shorter (patch notes) |
| Last guests | stands still at 21:00 | no new table guests, those inside may finish; late drive-thru cars can still wait (review) |
| Closing | stands still | clear tables, order for tomorrow, put food into fridge and freezer |
| End | - | walk to the car outside, hold the left button. Needs: no guest left (also none in the restroom), computer switched off, lorry closed and gone (guide; French review, November 2026) |

A longer day doesn't bring more hours, the clock only runs slower (review, December 2024). You can also close early, but lose income and popularity (review, June 2025).

## Chain of work, step by step

### Buying and storing
1. Computer: press the tower, wait about ten seconds until it runs (Japanese wiki). Market: put boxes into the cart, up to a maximum per item (three stacks of paper, six boxes of patties at level 1; seen in `063`). Pay.
2. The lorry comes to the back door and honks (`096`). Open its doors yourself; it leaves when you close them again.
3. Carry each box inside, one by one. One player timed three minutes for goods worth more than 1,000 dollars (review, October 2025).
4. Store it: a small snowflake on the carton means cold (`082`). Frozen goods go into the walk-in cold room or one of two kitchen fridges, milk, cut vegetables and opened sauces as well; paper, cups, oil and buns on any shelf.

**What survives the night** (TheGamer; review of a Japanese pair, December 2024; many other reviews):

| Stays if in the fridge or cold room | Stays anywhere on a counter | Always gone |
|---|---|---|
| cut vegetables and cheese in trays, raw patties, frozen boxes, milk, opened sauce cans | bags of buns, stack of wrapping paper, cups, coffee beans, paper bags, oil, unopened sauce cans, trays | everything cooked, fried or half cooked; single sheets of paper; fries in a basket |

**Whole vegetables** in their crate seem safe on any shelf (TheGamer; Japanese review with 53 helpful votes, December 2024; pictures `015`, `078`), although GameRant and Famitsu advise to cool them. If the fridge door is left open, its content is lost too.

### Patties
- Put raw patties on the grill by hand or straight from a tray, one per click; a violet ghost shows where the next one will lie (`095`); guides advise six at a time, more fit (twelve seen in `034`).
- Each side has its own doneness. Turn at about 100 %. Best is 95 to 100 %; up to 110 or 120 % is still accepted, then it is burnt and guests complain (guides and reviews differ on the exact limit).
- The outer edge of the grill is hotter and cooks faster (review of the game's Chinese translator, December 2024).
- Since 0.4.0 one click with the spatula in the hand turns a patty; before, it had to be lifted.
- **Cheese:** cut slices lie in a tray. Lay one on the patty right after turning; it melts to 100 % at once and doesn't burn.
- Cooked patties stay good all day and never get cold. So everybody grills in advance.

### Fryer
- Fries, nuggets and chicken patties fry in baskets, two per basin, two basins per fryer. A basket holds 120 fries counted as pieces (seen in `043`); a carton of frozen fries fills four baskets, and two baskets give about twelve small packs (TheGamer). Good at 95 to 105 %, burnt above 120 %. Tipped-in fries can't go back into the bag.
- **Oil:** one can fills one basin. Each basket adds 12.5 % dirt, so eight baskets per can. Above about 80 % the food is marked "bad condition". Empty the oil with the black can by holding the button (one can takes half a fryer, so two trips), pour it into the barrel by the dumpster, then pour in a new green can (guide; review).
- Fries must go into the heated station or they get cold: loose ones on the right, up to fifteen small packs on the left (`086`). Packed by hand into small, medium or large cups. Nuggets and chicken patties need no warmth.

### Building the burger
1. Sheet of wrapping paper, bottom bun on it.
2. One or two patties (beef) or one chicken patty.
3. Exactly the ordered number of slices and squirts: lettuce, tomato, onion, pickles, cheese; ketchup, mayonnaise, mustard.
4. Top bun, then E to wrap. After that nothing can be changed.
5. Write the order number on the paper.

Vegetables need no cutting: a whole lettuce dropped into a black tray turns into leaves (guide). Big sauce cans refill the squeeze bottles.

### Drinks, ice cream, coffee
- **Soda:** cup under the right button, ice first (none, one or two portions), fill, put a white lid on (finished cups in `005` carry one). Six drinks. Drinks without ice get warm sooner. Since 0.3.0 each drink hangs on a syrup box in the back room that runs empty.
- **Ice cream:** vanilla or strawberry, pull and done. Melts fast, make it last.
- **Coffee:** fill beans into the two containers on top (they may stay overnight). Cup under the spout, one press for a normal coffee (70 % full), two for a "doubleshot" (100 %). With milk: milk into the steel jug, press the jug symbol to heat it, pour the ordered number of portions into the cup, only then the coffee (TheGamer). A Steam coffee guide counts four kinds: regular, double, and most likely each of the two with milk (the last two are a guess: the part of the guide we read names only the first two). With double milk it takes a full minute (review, March 2025). The game has no lesson for it.

### Serving at the table
1. A guest stands at the till. The screen shows the parts and the price. **Confirm** or **cancel**; to cancel costs less good will than to serve a wrong order (TheGamer).
2. The receipt comes out; put it on a free tray on the counter.
3. The guest sits down at a numbered table; the order appears on the kitchen monitors.
4. Fill the tray. Press E on it: "Ready", green tick (`087`). If the guest has already left, the receipt is void and the tray can't be marked. "Ready" does not remove the order card from the monitors; it goes when the guest has the food (`07-controls-and-interface.md`).
5. You or the server carry it to the table; the server doesn't notice a wrong burger. The guest cheers or complains.
6. After eating he leaves money, tray and rubbish on the table. The money must be picked up, by a player or the busser: a meal whose money is left lying is not paid (Japanese review, December 2024). Rubbish into the bin, tray back under the till.

### Drive-thru (level 15)
A sound tells that a car has stopped. Confirm at the second till by the window; its receipts start with "DR". Only then the car rolls up to the window. Put a paper bag on the shelf, drop the food in, open the window, hand the bag over (`084`). The receipt is only a reminder for you. The bag can't be looked into from outside, so forgotten parts are found out too late. No worker does this job.

### Online orders (since 0.6.0, November 2026)
Orders arrive on the screens, are packed and labelled, then carried on a motorcycle to an address in the small town, by a player or by a hired driver. Too slow means cancelled and food thrown away; there is no clear message for a new one (review, December 2026). All three order types can be switched off one by one (patch notes).

- **What is carried:** a package and its receipt (0.6.1 mended a receipt that stayed stuck in the player's hand after riding the motorcycle with a package). Burgers for online orders can be labelled since 0.6.2.
- **What it brings:** popularity, money and experience; since 0.6.2 all players see what the hired driver's runs earn (patch notes).
- **Not found:** how an order is taken on, how the address is shown or found, the time limit, and how much a delivery earns (looked in patch notes 0.6.0 to 0.7.0, the official site, the store page, the reviews since 21 November 2026 and a web search).

### Rubbish and bins (bags since 0.5.0, June 2025)
- Rubbish and unwanted food go into bins and can be taken to the dumpster (achievement "Clean Restaurant").
- Since 0.5.0 the bins use trash bags, sold in the market (patch notes; official site: "Trash Bag & Emptying Trash Bin"). They fill up, must be emptied and get a new bag (reviews, September 2025 and November 2026).
- The guests' waste station on the shop floor needs no bag and never has to be emptied (review, September 2025).
- One co-op pair could not put new bags in although they had them (review, October 2026).
- **Not found:** how much a bin holds, what a full one blocks, the price of the bags.

## Guests

- **Arrival:** a steady trickle all day, no rush hours. Up to four things per order (review, March 2025).
- **Known rates:** 10 to 12 guests a day in several saves up to level 15; 12 to 15 at level 15 on Normal (TheGamer); 15 a day at level 16 alone with a ten minute day; under 20 a day on Easy late in the game; 100 a day for three players on Nightmare at level 30 (reviews of 2025 and 2026).
- **Patience:** a hidden clock that nothing in the kitchen shows. Its length depends on the difficulty step (table under Difficulty). One solo player timed 2.5 minutes until the order is taken and 3.5 minutes until the food must be there (review, July 2026), close to the Normal values.
- **No free table:** guests leave annoyed.
- **Mistakes:** wrong parts or wrong temperature cost popularity and sometimes the payment. A guest who gets a wrong burger but a perfect rest eats, complains and still pays (review, October 2026).
- **New goods:** from the day after an unlock guests order the new item, whether it is in stock or not. It can already be bought in the evening before (review, August 2025).
- **Restroom:** some guests go there after the meal. Entering a cubicle just before them costs reputation (review, August 2025).

## Staff

| Worker | Hired from | In the game since | Does | Doesn't |
|---|---|---|---|---|
| Server | level 5 | launch | carries trays marked "Ready" from the front counter | cook, take orders |
| Busser | level 5 | launch | clears tables, brings the money | bring trays back under the till, so they run out |
| Restocker | level 5 | 0.3.0 | carries boxes from the lorry | sort: he uses any shelf |
| Cashier | level 5 | 0.4.0 | confirms orders, puts receipts on trays | fill cups, serve the drive-thru |
| Driver | not found | 0.6.0 | delivers online orders | |
| Cook, up to two | not found | 0.7.0 | grills beef, fries fries, nuggets and chicken; you tell him what and how much | build burgers |

Level 5 for the first four: GamerBlurb and a review of November 2026. For driver and cook no level was found (patch notes, official site, reviews, web search).

Hiring: computer, Management, Hiring. Pay by the hour (2.50 dollars). A trick: hire the restocker before opening, let him unload, dismiss him before the clock starts, and he costs nothing (review, September 2025).

**Known faults:** the cashier gets stuck with a tray when no tray lies under the till, when six trays stand on the counter, or when orders come after nine; the cure is to fire and hire again (reviews; partly mended in 0.5.1 and 0.5.2).

## Difficulty

| Step | Since | Patience at till / for food (min) | Effect as far as known |
|---|---|---|---|
| Easy | launch | endless / endless | guests never lose patience |
| Normal | 0.2.0 | 2:45 / 3:30 | fewer guests and longer patience than before, made for single players |
| Hard | the old Normal | 2:10 / 2:35 | full stream of guests |
| Very hard | the old Hard | 1:50 / 2:05 | three practised players just manage it up to the last level (Japanese review, February 2026) |
| Nightmare | the old Very hard | 1:15 / 1:30 | feels like five orders a second (Brazilian review, own translation); a team of three satisfied 30 of 100 guests |

The patience times come from a player's Steam guide, "Customer's patience guide", tested on every step in January 2025; whether later patches changed them was not found. The first clock runs from arrival until the order is taken, then a new, longer one until the food is on the table. A drive-thru guest has only one clock, the first value, from arrival until the bag is handed out.

Higher steps bring more guests and less patience, not new rules. The game doesn't say what a step changes, and it does not count the players: five friends are bored on Normal and overrun on Nightmare (reviews of 2025). The step can be changed during a running save.

## Physics

- Every bun, onion and box is a loose object. It falls, rolls and lies where it was dropped, but nothing breaks, spills or gets dirty.
- Players push each other unless collision is switched off (for friends on narrow ways an important switch).
- Boxes can be put down by the back door and in the storage area, not on the kitchen floor (review, October 2025).
- An invisible wall stops the jump over the front counter; several players ask for this shortcut.
- Piles have no limit: towers of patties reach the ceiling.
- The motorcycle can get stuck; an "unstuck" button came two days after its release.

## Together

- One to six players. The host owns the save, money and rights. Guests join through friends, the public list or a password.
- **Rights** for guests: open the shop, order goods, throw things away, touch things. Personal ban list since 0.3.0.
- Only the host hires and fires; so guests can't earn the achievement for firing.
- **Usual jobs with three:** burgers; drive-thru and fries; counter with drinks, ice cream, coffee. With four, one more at the grill or as "floater".
- **How it feels by number** (German review, March 2026, own translation): alone pure stress, two hardly a break, three better, four child's play, five time for a harder step.
- Early hours are dull for groups: with plain burgers only two people have work (review, 2026).

## The first 15 minutes

1. Choose a save, difficulty, day length. You stand in the car park beside your car.
2. A short tutorial of five to ten minutes starts (Nerdy Bird Games): type the restaurant's name; it lights up over the door.
3. Walk in, find the computer, open the Market. You have 1,000 dollars. Buy patties, buns and wrapping paper; a sensible first cart costs 148 dollars (`097`).
4. The lorry honks. Carry the boxes in. Learn "open box", "take", "put".
5. Lay six patties on the grill, watch the per cents, turn them. The first ones usually burn, which Nerdy Bird Games calls frustrating.
6. Bun, patty, bun, wrap: "First Burger" achievement (91.8 % of players have it).
7. Turn the sign to OPEN. The clock runs, the first guest wants a plain hamburger.
8. Confirm, receipt, tray, table. A loud cheer. Money on the table some moments later.
9. About ten guests come. Between them there are minutes without work; some players get bored here, group players even more.
10. Nine o'clock. Clear up, go to the car, see the page with money and level.
11. Day two or three brings ketchup at level 3: for the first time orders differ.

## How it teaches

- **Tutorial by doing** for the first burger, then nothing forced.
- **Yellow notes with a question mark** hang on every machine and start short films.
- **The label with a number** is the real teacher: burnt at 125 %, next time you look earlier.
- **Weak points:** the drive-thru opens without a word; what spoils, how coffee and milk work and how the day ends are learnt from guides and friends. New goods are named only on the page at the end of the day, which many skip (GameRant).

## What the player decides

| Decision | Real choice? |
|---|---|
| Where each thing lies | yes, the best one in the game |
| How much to cook in advance | yes: too little means panic, too much is thrown away |
| Which order first, which to give up | yes, under time pressure |
| When to stop buying | partly: at first the purse is tight; later it depends on the save, and some groups never run low again (`03-progression-and-economy.md`) |
| Which menu, which price | no |
| Which level reward | no |
| Whom to hire | early yes (30 dollars a day), later all |

## Tricks of experienced players

- **Cook before opening.** Only drinks, ice cream, coffee and fries have a temperature that counts; patties, nuggets and chicken wait all day. Experts lay out dozens of bottom buns with a patty and add the wishes later (`012`).
- **Fries stay hot in the lifted basket,** so a full basket can stand beside the drinks.
- **Tray or container in the hand:** patties go straight on to the griddle and off again; the spatula is only for turning.
- **The guests' waste station** swallows all rubbish and needs no bag.
- **Two clocks run one after the other,** first at the till, then at the table. One player confirms late on purpose to win time and dismissed the cashier because she was too quick (July 2026); another confirms at once, because the second clock is the longer one (December 2024).

(First four: Japanese review, October 2026.)

## Where tension, laughter and satisfaction come from

- **Tension:** two clocks that pull in opposite directions. Patties want you at the grill while a guest wants you at the till. At level 15 a third place in the opposite corner joins in. One player: "The game is pulling your focus across too many simultaneous timers".
- **Laughter:** serious work, silly people. A friend shouts for buns while another builds a tower of pickles; a guest screams with joy over one plain burger.
- **Satisfaction:** a table with twenty prepared buns at 8:59 by your own clock; the last tray of the day; a guest who gets a five-part order right within seconds. Tidy rows matter as much as money.
- **Flat moments:** waiting for the next guest on Easy, unloading, pumping oil, the fifth day with the same three jobs.

## Timing sheet

| Action | Time | Source |
|---|---|---|
| One day | 8 to 15 minutes | patch notes, reviews |
| Soda with ice | about 15 seconds | review, March 2025 |
| Coffee with double milk | about 1 minute | review, March 2025 |
| Emptying the oil can into the barrel | hold about 5 seconds | review, December 2024 |
| Guest waits for the till | 2:45 (Normal) down to 1:15 (Nightmare) | Steam guide, January 2025 |
| Guest waits for food | 3:30 (Normal) down to 1:30 (Nightmare) | same |
| Gap between guests on Easy | 1 to 2 minutes | review, October 2025 |
| Level 15 alone | 6 to 8 hours | reviews |
| Grilling one side of a patty | not found (guides give only per cents) | |
