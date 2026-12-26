# Kebab Chefs! Restaurant Simulator: gameplay

Sources stand in brackets. N12 or P12 is a player review by its number, "news" is a developer post on Steam with its date, a file name is a picture in `images/`. Everything describes version 1.0 and later (June to December 2026) unless a date says otherwise.

## 1. Goal, winning and losing

- **Goal of the story:** make the father's old kebab place the best in town, win over seven gourmets one after the other, then beat the "Master" who controls the city's chefs (career text, `051-game-modes-screen-career-hard.jpg`).
- **Goal of a day:** cook enough of every dish on the menu so that nobody leaves hungry, with as many stars as possible.
- **Winning:** after the Master the story is over, but the same save goes on as a sandbox, whatever the result of the last fight (news, 2026-06-10).
- **Losing:** there is no game over screen in the reports. What can happen: bad stars, guests who walk out, fines, spoiled stock, debts at the bank, a closed day. The achievement "Customer Happiness!" is for a day without losing a single guest (Steam achievements, 68.7 % of players have it). One player says the health inspector closed his place because of one spoiled plate stuck in a wall (N362).
- **Pressure:** set by the player himself through the number of dishes on the menu (up to 10), the number of guests that brings, and the difficulty.

## 2. One day, step by step

| Phase | Clock | What the player does | What he decides |
|---|---|---|---|
| Wake up | 08:30, stands still | Gets up in the flat, walks a few steps to the restaurant | Decorate at home or go to work |
| Menu | stands still | Opens the tablet (Tab), app "Menu", adds 1 to 10 dishes; sees the forecast of guests ("Customers: 104 - 130") and the tag bonuses | Which dishes fit together, how many he can manage, which ones a gourmet asks for |
| Shopping | stands still | Walks to butcher, market and greengrocer, fills a basket, gets one box per purchase | How much to buy, what is in season, what may rot |
| Preparation | stands still | Cooks one or more rounds of every dish, stores extra plates in fridge or freezer, sets one plate on each serving counter | How far ahead to cook |
| Open | runs | Turns the sign from CLOSED to OPEN; at least one dish must be on a counter (news, 2024-01-26) | When to open; new dishes can no longer be added (news, 2025-05-13) |
| Service | runs, until the evening | Refills empty counters, reheats, collects money, takes plates away, washes, mops, throws rubbish away | What to do first |
| Closing | stands still again | Message "Work is done for today, tidy up and close the shop" (translated); puts food in the fridge, closes fridge doors, cleans; a day-end screen with a graph of customer numbers follows (patch notes, 2024-03-15) | Clean now or risk a fine |
| Evening | stands still | May visit the pub, decorate, shop and cook for tomorrow | Prepare tonight or tomorrow |
| Sleep | next day | Goes to bed; the day is saved. Since 1.0 one can also save at any time from the ESC menu (news, 2026-05-08) | |

The clock only runs between opening and closing (Lawod guide, 2026-10-01; N295). That is the most important rule of the game: preparation is calm and endless, service is short and loud. Real times named by players:

| Preparation | Service | Who |
|---|---|---|
| 10 minutes | 2 minutes | N1014, July 2026 |
| 30 minutes | 2 minutes | N432, November 2024, few guests |
| not named | about 10 minutes | N120, March 2024 |
| almost two hours for one whole day, alone | | N506, December 2024 |
| 3 to 4 hours for ten dishes in good numbers | | P184, July 2024 |

One player reports that no new guests come after 16:10 (N1031). The hour at which the day ends was not found.

## 3. The first 15 minutes

Put together from player reports, press and pictures; the exact order of small steps was not found in one source.

1. **Make a character:** face, hair, beard, body shape, clothes. "u can make yourself fat and balding, with a bushy beard, but sadly there are no socks and sandals option." (P53)
2. **Wake up in a small flat.** The tablet rings, the father is on the line (N581, P386).
3. **Go outside.** Quest ribbon "Family Heirloom: Meet with your father in front of the old restaurant". You have level 1 and 5,000 coins (`001-day-1-street-family-heirloom-quest.jpg`).
4. **The father hands over the keys** of the run-down place (GameSpark, 2024-01-22). An exclamation mark floats over his head (N115).
5. **Clean and renovate:** throw rubbish away, sell three broken pieces of furniture, put new wallpaper on, buy a table and counters on the tablet (N434, N1037, N438). The game forbids everything else with "you can't do that in the tutorial".
6. **Shop** with the father's advice; he introduces the greengrocer Yusuf (P14).
7. **Light the grill:** first kindling, then coal (news, 2024-01-20).
8. **First dish: Grilled Beef.** Cut a rib-eye into two slices, 3 g salt, 3 g black pepper, grill both sides, add a tomato and a piece of parsley (SteamAH recipe list, 2024-01-20; `004-prologue-guest-eating-first-steak.jpg`).
9. **Pin the recipe** with G, put the plate on the serving counter, open the shop.
10. **First guests** take the food, eat, raise a hand; click them, take the money and the plate, wash up, mop, close, sleep.
11. **Day 2: the enemy shows himself.** The Master comes and provokes you; from now on the aim is clear: win over his critics, then beat him (P11). Soon after, Juan introduces himself (N551).

Weak spots: some players needed almost an hour because a step did not count (N792), others never got through; 77 % of all players have the tutorial achievement (Steam, 2026-12-25). Text cannot be sped up (N10). "Pin the recipe" does not say which key it is, and nothing blinks (N1021). The mincer is not explained at all (N980).

## 4. Cooking

### 4.1 How a dish is made

Every ingredient is a separate thing that you pick up, cut, season, heat and place. A recipe page lists the steps in groups: Preparation, Slice, Add to the Plate, Serve hot (`032-serving-counters-with-rating-cards.jpg`). Since 1.0 the pages use pictures and icons instead of long text (news, 2026-04-17).

| Step | How it works |
|---|---|
| Cutting | Lay the thing on a board and click; one click makes about four slices (P71). A slower animation gets faster with a perk. Whole things such as rib-eye give two slices |
| Autoslicer | Machine for vegetables, cuts at the push of a button (news, 2024-11-12). Fish does not fit in, it must be skinned by hand (news, 2026-03-30) |
| Seasoning | Shakers work in grams; most recipes want 3 g of each spice (SteamAH). The dish shows how much is on it |
| Mincing | Meat and tail fat go through a mincer into a bowl; the bowl must stand under it (N980). One round makes meat for four portions (P467) |
| Mixing | Bowl by hand or stand mixer for dough, cream and fillings; you may only take out what you put in |
| Shaping | Choose the shape of the dough with E, otherwise the wrong thing comes out (P467). Pizza, hot dog bun, burger bun, pretzel, pierogi and so on |
| Skewering | Push minced meat, meat cubes or vegetables on a skewer with a wooden handle; pull them off for plates without a skewer (P467) |
| Grilling | Put on the bars, turn once with R or a click, take off. Smoke rises; a small red flame icon means "ready" (Lawod) |
| Spit | Build the meat tower, let it brown, shave it with the long knife; a ring fills around the pointer (`017-doner-cutting-with-progress-ring.jpg`). The spit is reset every day (news, 2024-01-20) |
| Soup | Fill a pot with 1.2 litres under the tap, the litre display stands on the pot (`020-pot-under-the-tap-with-litre-display.jpg`); add things, boil, pour into bowls |
| Frying | Fill the fryer with sunflower oil (news, 2024-03-14), lower the basket, lift it, let it drip |
| Baking | Trays or forms in the electric oven; time on the oven |
| Pan and egg cooker | Raw eggs into the pan, boiled eggs from the egg cooker, crack them afterwards (news, 2024-10-05) |
| Sushi | Cooked rice, fish skinned and cut, rolled with a bamboo mat as a small hand game (news, 2026-05-08) |
| Ramen | Fresh noodles are made first, then broth and toppings (news, 2026-05-08) |
| Decorating sweets | Pastry bag, food colours, fillings, sprinkles with a small shovel (`069-icing-a-donut-with-pastry-bag.jpg`) |
| Plating | Hold the plate and click the things to gather them quickly, or place each part by hand. Placed things stay where you put them, nothing slides off (P71) |

### 4.2 Worked examples

| Dish | Steps |
|---|---|
| Tomato Soup | Pot with 1.2 l water; 2 tomatoes, 1 milk, 1 butter; boil; bowl; parsley on top |
| Tomato Kebab | Rib-eye and tail fat through the mincer; 3 g salt, 3 g chili; knead; form on the skewer; grill and turn; potato, tomato and onion as side; plate |
| Hamburger | Flour, yeast, 3 eggs, butter into the mixer; shape buns; bake; form a patty from a rib-eye slice with 3 g salt and 3 g pepper; grill; onion and potato; put together |
| Pierogi | Fill dough with potato mix, fold, deep-fry, then finish in a pan (news, 2024-11-12) |
| Pizza | Dough; tomato sauce with garlic; mozzarella; toppings; oven; own round pizza plate (news, 2024-10-05) |
| Pumpkin Soup | Carve a pumpkin, cook the soup, serve it in the pumpkin (news, 2024-10-30) |
| Coffee (Bakery) | Grind, press the powder, brew, froth milk, pour (news, 2025-06-30) |

Ingredient lists for 57 dishes of October 2024, and the later dishes by name, stand in `02-content.md`, part 5.

### 4.3 The rating

When a plate reaches a serving counter, a card appears at once with stars and a comment. The dish is judged by **seasoning, baking, timing (heat) and ingredients** (news, 2024-01-19).

- Scale in 1.0: up to 5.0 (P850). In the first months the number grew with the level of the dish (17.0, 16.6, 3.2 in `034-old-rating-cards-above-counters.jpg`).
- Faults: raw, overcooked, too salty, too spicy, too sweet, missing ingredient, wrong plate, cold, spoiled, fallen on the floor (achievements).
- **The game is mild.** Missing salt or another kind of burger still sells (P467). Vegetables at the side of a kebab need not be cooked for 5.0 (P850). Food from the floor counts as normal (P20).
- **Heat counts.** Hot dishes must be hot at the counter. Cold ones, such as cake, come straight from the freezer; the pretzel is fine at any heat (P467).
- **The microwave costs stars since 1.0** (P812, P846, Neon Lights Media 2026-06-29). A kebab reheated on the grill, turned until hot, scores better (P850). Soup must go back on the stove (Lawod).
- Better stars and many sales raise the price of the dish (P850), and give experience.

### 4.4 Cooking ahead

Finished plates keep for days in fridge or freezer. So the best plan is not to cook to order but to cook a stock: "nothing is cooked to order, I pre-cook everything" (P100). Players own 5 to 10 fridges and several microwaves late in the game (N295, N334). Many love this freedom (P126, P304), others find it kills the thrill (N120, N251).

## 5. Serving counters and portions

- One counter holds one dish of one kind. **One plate on it gives 4 portions**; the Bakery bonus makes it 5 or 6 (P848). Cakes and pies fill eight plates from one baking (P848).
- One counter per dish on the menu; a second counter with the same dish is not allowed (N666, P846). So a favourite dish can run out every few seconds.
- An empty counter makes a sound but there is no list that says which one (P97, N295).
- The plate can be taken back only while all portions are still there (N339). Hold X to remove it (`032-serving-counters-with-rating-cards.jpg`).
- In Hard mode and in the Bakery there are no self-service counters (see 11 and 12).

## 6. Guests

### 6.1 What a normal guest does

1. Appears in the street and walks to the door; groups of two to four come together since version 0.2.2.
2. A speech bubble shows the dish he wants, always one from the menu.
3. He walks to the counter with this dish, takes a portion himself, sits down on any free chair, eats it with a fork and says "Mmh!" (N295).
4. He raises his hand; a click by you or a waiter puts the money on the middle of the table, and the dirty plate stays.
5. Some then use vending machines, or go to the garden.
6. He leaves.

### 6.2 What he notices and how he reacts

| Situation | Reaction |
|---|---|
| Dish is there and good | Green smiley, pays full price |
| Dish is empty | Waits. Players name 10 seconds (N765) to 30 seconds (N295); the face turns yellow, then red; he leaves angry |
| Restaurant full, no chair, no counter | Queue in front of the door with red faces (`014-queue-with-red-angry-faces.jpg`) |
| Very spicy food | A special effect while eating (N339) |
| Bad food | Complains, but mostly still pays (P48, P123) |
| Table in the toilet room | Sits there and smiles (`040-guest-eats-in-the-toilet-room.jpg`) |
| Raw meat thrown at him | No reaction (N752); an achievement counts vegetables thrown at faces |
| Decoration | No reward for a fine room in the first versions, only bragging rights (N251) |

Number of guests: a forecast such as 12 - 16 (day 7), 55 - 69 (day 6 of a rich save), 104 - 130 (day 321) stands in the task box. It grows with level and with the dishes chosen. In early 2024 each dish brought its own number, for example Baklava +20 and Grilled Beef +7 (P31).

### 6.3 Special visitors

| Visitor | Role |
|---|---|
| Gourmets | See 9 |
| Health inspector | Comes for spoiled food, food outside a fridge, open fridge doors and dirt (Lawod guide, 2026-10-01; news, 2024-02-02). One fine for each spoiled thing (news, 2024-02-06). The sums were so small at first that they did not matter (P20) |
| Cats | Since 1.0. First they made trouble, after protests they only want to be stroked and fed (news, 2026-06-10) |
| Santa | Christmas guest who leaves tree decoration (news, 2024-12-24) |
| "Steam NPC girl" | A woman on the bench in front of the shop who asks for a Steam review; much hated (N944, N1054) |
| Twitch viewers | From February 2024 until 1.0 viewers could order with `!menu<number>`; removed later (news, 2024-02-02; N809) |

## 7. Dirt, plates, spoilage

- Each plate cabinet holds 20 plates; no clean plate, no service (`023-industrial-kitchen-fryer-and-plate-cabinets.jpg`).
- The industrial sink takes a tray of dirty plates on one side and gives clean ones on the other (news, 2024-05-16). Only this steel sink can wash; the pretty ones are decoration (P467).
- Guests and accidents leave stains, crumbs, boxes and even puddles on the floor; mop or hire (P315). Rubbish goes into bins.
- Plates and mugs break when thrown (news, 2025-05-09).
- Food outside the fridge rots overnight, with flies (`026-rotten-food-with-flies.jpg`). Garlic and potatoes keep (news, 2024-01-23). Fruit and vegetables out of season rot even inside a fridge; the developer admits this was not clear (news, 2026-07-23).

## 8. Helpers

- Waiters and cleaners can be hired on the tablet from about level 10, up to eight in all (achievement "Fully Staffed").
- You tick jobs for each one: collect money, bring plates away, wash up, clean the floor. Two round icons over the head show the jobs (`037-waiter-with-task-icons-and-plates.jpg`).
- They carry up to five plates at once (news, 2024-05-16).
- In Hard mode you mark a plate and a waiter brings it to the right table (news, 2026-06-10).
- They never cook, shop or refill counters; many players wish for a cook (N557, P597).
- They get stuck, walk through counters, queue at one sink (N270, N295, N1004). In the evening they stay in the shop; one player finds that creepy (P168).

## 9. Gourmets, the boss fights

**Rule:** open the page "Gourmet Chefs" on the tablet. Each card shows the food groups the critic likes, the rewards and up to three tasks, such as selling 20 burgers or 30 hot dogs (P467), or the three dishes Pineapple Kebab, Chicken Salad and Falafel for Abby (`045-gourmet-cards-tablet.jpg`). When all are done, you invite him; he comes the next day, sits at a table with a yellow star over his head and tells you his wish. The card then carries a green stamp "GOOD TASTE!" when you win, and the prizes are yours. When you fail, he shouts and walks out (N928, N1054), and you may invite him again. Between two critics lie many levels; one player counted about 100 levels, 15 hours alone (N600). It helps to look at a critic's card early, because only the listed dishes count.

| No. | Critic | Taste | Challenge as told by players | Reward |
|---|---|---|---|---|
| 1 | Juan (first called John) | spicy | Early access: Chicken Legs with double chili (6 g). In 1.0: asks for "three of your best dishes" and means chicken wings (N1054) | first set of machines, trophy |
| 2 | Tony | fast food, bakery | Three mystery boxes, you choose one (rice for a yogurt soup, a chicken plate, or a beetroot kebab). In 1.0 players report a wish for oven chicken, although the oven is his prize (N950, N982, N1026, P821) | spit for döner, oven, a dish |
| 3 | Sweet Girl Elena | world cuisine | A grilled star fruit, bought from the smuggler for 1,000 coins | a dish; in the first versions also other goods |
| 4 | Monsieur Anton | luxury | Riddles. Passed with Pepperoni Grill on a square plate (**pepperoni not for ours**); "round" means the pepperoni (N1026); one player passed with a burger on the square plate (N928) | a painting, a croissant dish |
| 5 | Green Abby | vegetarian | Entry tasks: Pineapple Kebab, Chicken Salad, Falafel (1.0). In 2024 she handed over a pineapple that no shop sold yet (P204). The dish that passes: a skewer of pineapple and green pepper with grilled potato and parsley (boss guide) | a salad and a soup |
| 6 | Leonardo the Inventor | pizza | A riddle in four paintings: jelly, three ravioli and a pretzel on one round plate, served cold. Jelly needs oranges, which cannot be had in spring (P850, N1026); two of the three are enough (P850) | pizza recipes |
| 7 | Daigo | Asian | mystery boxes, sushi or ramen (news, 2026-06-24) | Asian and seafood recipes |
| 8 | The Master | everything | the last cooking show, see below | end of the story, more things in the storage |

The solutions come from the Steam guide "Gourmet Chefs - Boss Recipe Guide" (updated 25 October 2025, before version 1.0). The order of numbers 2 to 5 is shown in `045-gourmet-cards-tablet.jpg`. Its scroll bar has room for eight cards, one before Tony and three after Abby. In September 2024, before Leonardo came, the pineapple lady was the fifth and last critic (P204). So Leonardo as number 6 is a safe guess. In the first versions Tony simply gave four things (flour, rice, yoghurt, parsley) without any hint, and players gave up there (N122).

What works: a face, a taste, a clear prize. What fails: riddles that can only be guessed, wishes for things you cannot own yet, critics who found no chair or never came (repaired in October 2026).

**The Master:** he calls you to a television cooking show in a kitchen with lava between the stations. You cook against the clock and must not step into the lava (news, 2026-06-10; Automaton, 2026-06-12). Whatever happens, the sandbox goes on. Only about 0.1 % of players had this achievement in July 2026 (N1000).

## 10. Seasons and festivals (since 1.0)

- Four seasons in each game year, shown on a calendar; trees, light and ground change.
- Fruit and vegetables are cheap, dear or missing by season.
- One festival day per season on the square. You bring your three best dishes to your own stand (P519) and play a small game, against friends or computer cooks, for tickets. A shop sells special furniture, decoration and clothes for these tickets.

| Season | Festival game |
|---|---|
| Spring | Washing dishes |
| Summer | Barbecue |
| Autumn | Shooting range |
| Winter | Rolling a snowball |

(Achievements, WeMod list, 2026-12-25.) Players find it unclear what to do (P948) and the prizes the same each time (N976); others say it "makes the plaza feel alive" (P519).

## 11. Difficulty

| Mode | Rules | Source |
|---|---|---|
| Easy ("Chill") | Cook every dish of the menu once; it never runs out until the end of the day. Since a patch the whole tutorial also runs here | news, 2026-06-10 and 2026-06-24 |
| Normal | Self-service counters, 4 portions per plate | reviews |
| Hard | No self-service: every guest gets his own plate at the table. Less income. No comments on your service. Since 1.0 you may mark plates so that waiters bring them | `051-game-modes-screen-career-hard.jpg`; news, 2024-06-29 and 2026-06-10 |

Hard mode alone with more than 60 guests was called impossible (N423); others say it is the best way to play, because serving by hand is fun (P467, P174).

## 12. Modes

| Mode | Place | Rules |
|---|---|---|
| Career | Neighbourhood | Everything above |
| Free Mode | The Studio | All dishes, stations and goods are free; no guests, no money: a training room (news, 2024-06-29; P536) |
| Master's Chef Arena | The Studio | 1 to 4 players against each other. Each round everybody gets a random dish. First a shopping phase in the pantry, only once per round, then a cooking phase; the plate must stand on the platform before time runs out; the Master judges (news, 2024-11-12). Complaint: food that must cool needs 1:45 minutes, longer than some rounds allow (N1000) |
| Business Rivals | An own small quarter with equal shops | Each player runs his own restaurant. Sabotage goods are sold at a table: health inspector 450, cat cage 300, brochures 300 (`076-rivals-sabotage-table.jpg`). Sandbox without end, can be saved; or Match with a set number of days, best restaurant wins, no saving (news, 2026-10-12 and 10-19) |
| Bakery DLC | Cafe in Paris | See 13 |

## 13. Bakery DLC

- Start with the patisserie of Monsieur Anton's home town; he guides you. Fixed rooms with a bar and a separate kitchen; furniture cannot be moved freely (N718).
- 15 families of baked goods and coffee (list in 02), almost all open after about five days (P588).
- Guests sit down, order by bubble, are served by hand and pay at the cash desk; others take packed goods from the To Go Shelf (Steam page of the DLC).
- Daily order: a letter in the mailbox asks for a special item; bake it, pack it, put it into the mailbox (news, 2025-08-08).
- No helpers, food does not spoil (N806), no star rating (N726).
- Coffee is a small craft with a real machine: grind, press, brew, froth. A player with 221 hours says he had waited many years for exactly this in a cooking game (P638).

## 14. Building and decorating

- Build mode (C) puts a hammer in the hand; furniture gets a green outline where it fits (`048-build-mode-table-with-green-outline.jpg`). Optional grid (G), snapping can be switched off, free turning.
- Everything moves except doors, windows and walls (P97). No walls can be added; players use screens and shelves (P881, P595).
- Wallpaper and floor by brush, piece by piece (`049-wallpaper-brush-on-one-wall-piece.jpg`).
- Outside: walls, awnings, objects in front of the shop (news, 2024-06-29); garden with pond, trellis, trees, camp fire.
- Signboard editor with letters, colours and pictures; much loved (N380, P929).
- The flat can be furnished in the same way.
- Unused things go to an endless storage. Selling gives half the price back (P229).

## 15. The two restaurants

| | First | Second |
|---|---|---|
| Place | Ground floor of a corner house by the parking lot | Stone house with red roof on the square, sign FOR SALE from day 1 |
| Size | One room, a back room meant as toilet | About three times larger, with garden (news, 2022-08-13) |
| Price | inherited | about 50,000 coins (player reports) |
| Change | closes for ever; furniture goes to the storage, loose things into a big box; prepared food is lost (P982, P848) | |

Players wanted to keep both open (P38, P106, P180).

## 16. The pub (not for ours)

A brick pub next door sells beer; several glasses blur the picture. There are darts, blackjack, horse racing with bets from 1 to 100,000 (P467), a piano and drums. It gives friends a place after work and many jokes, but the gambling breaks the economy (N108, N752, P108). **Not for ours:** beer, drunk effect, blackjack, betting. **Clean replacement:** a tea house with table football, darts, a dish-guessing game, an open stage for the instruments, and a small prize for the best plate of the day.

## 17. Playing together

- 1 to 4 players online; since 1.0 the connection is direct between the players (news, 2026-03-13). The save belongs to the host. Nobody can join while a day runs (N434).
- Money, level, recipes and festival things are shared.
- Work divides itself: one shops, one grills, one bakes, one washes and collects (P5, P24, P141).
- Emotes, throwing things and the pub are there only for fun.
- Faults: different players see different plates, stars or food (N85, N473); tasks count only for the host; sleeping or using the flat's door pulls everybody along (P269).

## 18. Handling and physics

- First person, one thing in the hand; since version 0.5 up to five things (news, 2025-08-08). A tray carries many small things at once (Lawod).
- Things fall, tip and can be thrown (hold the mouse wheel). Plates, bowls and mugs break.
- On plates, trays and in fridges there is almost no physics; things stick where they are set. Many praise that (P71, P31).
- Pots tip over when bumped, soup is gone (P467).
- Drawers push the player away (N1054).
- Slipping on food on the floor is possible and is the favourite joke in co-op (P960, P968, P971).

## 19. How the game teaches itself

| Means | Good | Weak |
|---|---|---|
| Father's calls and first quest | Personal, in the world | Blocks everything else, breaks in co-op |
| Pinned recipe | Always there while the hands work | Key not shown; words differ from those in the shop, for example yeast in the Korean version (P467) |
| Rating card with comments | Instant and exact | Sometimes wrong because of bugs |
| Task box | One line, clear | Covers other things at 2560 x 1440 (N1045) |
| Gourmet tasks | Push you to new food | Numbers unclear, riddles unfair |

## 20. Where tension, laughter and satisfaction come from

**Tension**
- "Always plan and prep ahead, but even then you still might run out of your preps and start panic cooking." (P848)
- The red face at an empty counter while the next kebab still needs its second side.
- Closing time with open fridges and the inspector at the door (P555 jumps over the fence to avoid him).

**Laughter**
- Friends burn meat, throw oranges into the soup (P296), hide in the pub: "Nimm deine Gurke von meinem Schneidebrett" (take your cucumber off my cutting board, P964).
- Nonsense the rules allow: a dining table in the toilet, döner from three days ago sold straight from the fridge (P957).
- Bugs that look like jokes: a waitress standing in a burning oven (P648).

**Satisfaction**
- A row of full glass cases before opening (`031-glass-cases-full-of-desserts.jpg`).
- A plate with 5.0 stars, a green face, coins on the table.
- One player calls it "just one more shift" energy (P241).
- A better layout tomorrow: fridge closer, counters nearer, fewer steps.
