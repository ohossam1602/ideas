# Cooking Simulator: gameplay

Numbers come from the Japanese fan wiki at atwiki (game versions 4.0 to 6.0), from the patch notes on Steam and from players' reviews, all read 2026-12-25. Full addresses: `12-sources.md`. Where versions differ, the text says so.

## 1. What the player does

You are one cook in one big kitchen, seen through your own eyes. You walk, look, pick up real things one after the other, work on them, and put the finished plate on a hatch in the wall. There is no list of buttons such as "cook soup". Every step of the recipe is an action with an object:

1. Read the recipe on a screen in the room, on the laptop, or pinned at the left edge of the view (`034-fourth-of-july-kitchen.jpg`, `010-recipe-on-the-kitchen-screen.jpg`).
2. Fetch the food from crates, shelves or the refrigerator. In Career the click buys it: the price is taken at that moment.
3. Weigh, cut, season, pour, mix.
4. Heat it with one of six methods.
5. Put it on a plate, bowl or casserole dish.
6. Place the plate on the serving hatch (a small lift) and send it.
7. Read the marks, collect money, fame and points.

What the player decides: in which order to cook, what to prepare before opening, whether to take a step exactly or fast, when to serve, which dishes to own and offer, which skills to buy, what to repair.

## 2. Goals, winning and losing

| Mode | Goal | You win when | You can lose |
|---|---|---|---|
| Career | From a ruined kitchen to a restaurant with five fame stars | The food critic gives you the fifth star. A page of statistics with "Congratulations" appears and you may go on (P120, Polish, 2020) | Fame falls after bad or late dishes, a guest wants the money back, money can run out; a wiki and one reviewer speak of bankruptcy. No "game over" screen was found described in any source |
| Sandbox | None | - | Nothing. Money is 999,999, all is open |
| Leaderboard Challenge | Best score for one dish | Your place in the world list, best mark and time | - |
| Contest (Food Network add-on) | A number of stars within a time you set yourself | All stars in time | Time runs out |
| Winter Holidays | A feast for up to 8 guests with likes and dislikes | All guests served well | Time runs out |
| Add-on careers | See section 13 | - | - |

There is no difficulty choice in Career. What changes the difficulty:

- **Relax Mode** (since 2022-03-30): the time limits of orders are off, the day still passes. Can be switched on and off on the laptop since 2022-10-25. A player reports that a few orders "in a hurry" still kept their limit in February 2023.
- **Own menu** instead of the full one (since June 2021): you choose which dishes guests may order, at least five.
- **Perks and skills** that slow burning, lengthen clocks or steady the hand.
- **Recipes** marked with one, two or three chillies.

## 3. The working day

| Phase | Length | What happens |
|---|---|---|
| Preparation | 3 minutes, longer with a skill | No orders. You buy, cut, season, boil soup. Food never spoils, so work done in advance keeps for days |
| Opening hours | until 17:00 on the clock in the room | Orders ring in. After 17:00 no new ones; the open ones must be finished |
| Cleaning | 4 minutes, longer with a skill, can be skipped | Pick up shards one by one, mop, wipe with a sponge, empty bins, prepare for tomorrow |
| End of day | menu | Income, costs, marks, new level, best photo of the day; new recipes are bought with cooking points; the game saves. In 2019 the player had to take one of three offered recipes here, and many reviews complain about that force |

A whole day lasts about 30 minutes (developers, as reported by gamepressure 2019; a reviewer says the same). After half of the day you may skip the rest without punishment (since 2022-03-30). On random days a **contest** takes place: guests order only fish and seafood, or only pasta and soups, the judging is stricter, and the first three places bring a trophy (a fish or a ladle). The fan wiki guesses that you need about five recipes of the kind before it appears.

## 4. Orders and guests

- Nobody comes in. A bell rings, a line appears in the upper left corner, and the screens show picture, name and clock of the dish.
- **How many at once** depends on fame: none or one star 1 order, two stars 2, three to five stars 3. Reviewers speak of three to four late in the game.
- **How many a day:** about 3 to 5 at first, about 7 later; players who live on ready soup reach about 20, and one reports 86 as a record.
- **When they come:** the program looks at what you are doing. While a soup boils for two minutes it is more likely that a second order arrives, so that you are never idle (developers, 2019-02-18). A new order follows soon after you serve, so experienced players hold a finished dish back until the last second to stay in control.
- **Clock:** each dish has its own limit (Baked Trout 7 minutes in a picture of 2020). One minute before the end the word HURRY UP appears, then OVERTIME; you may still serve with a loss. At last the guest goes home and fame drops.
- **Dish of the day:** one dish is ordered a little more often than the others. With the perk Manager's Trust you choose it.
- **Special guests:** orders of "Yelpers" (by the name, people who write reviews on the web) and of the food critic have icons of their own. The critic comes the day after your fame bar is full. If the dish passes, the next star is yours. Players find this exam too easy: a dish of two or three stars can be enough, and the critic for the fifth star may order the same dish as for the second.
- **What they notice:** weights, amounts, seasoning, heating method, doneness, serving temperature, time. **What they do not notice:** the look of the plate, the order of the parts, the shape of the cut (only the weight counts), that the food lay on the floor, that the soup is a week old. This gap between strict and blind is the source of many jokes and of many complaints.
- **What they say:** short standard comments, at most three complaints per dish. The same lines come back often.
- **Money back:** for a very bad dish the guest asks for a refund. With the perk Refund you may choose to pay in place of losing fame.

## 5. How a dish is judged

After serving, a card shows (`044-order-result-all-perfect.jpg`, `045-guest-complaints-bad-cutting.jpg`, `043-result-window-with-money-and-fame.jpg`):

- **Taste** 0 to 5 stars, made of three parts: *flavors* (right ingredients, right amounts, right seasoning on the right part), *technique* (heating method, doneness, cut size), *temperature* (hot or cold when served).
- **Realization time** 0 to 5 stars.
- **Overall** 0 to 5 stars, then fame, cooking points, price paid, tip, and 3.00 for a returned plate.

Rules a designer should know:

| Rule | Example |
|---|---|
| The judging is pure arithmetic on numbers such as weight, millilitres, degrees and seconds. The recipe text is only one way to reach them | Twice the amount with twice the salt and oil still gets full marks, because shares count |
| Decimal parts count, although the label shows whole grams | Salt that misses a small shrimp is missing in the sum |
| Seasoning is spread over the pieces when you cut | So season first, cut afterwards |
| Recipe lines such as "Add to a Pot" (`images/070-shelter-recipe-book.jpg`) mean into the liquid, not onto the pieces | Salt that lands on the potatoes counts as too much on them |
| Sauce poured over at the end can count as extra seasoning | Pour the sauce first, then lay the meat on it |
| Contents have an upper limit: a tomato holds 4 ml of oil, mozzarella 2 ml | Some recipe amounts could not be reached (N41, Chinese, 2019) |
| Two sides of a steak are counted apart | It must be turned |
| Two or three grams beside the target are "Bad cutting technique" | The most hated line of the game |
| Any extra item on the plate is an "unwanted product" | Nobody can improve a dish |
| Cold soup may still earn 4 to 5 stars in many reports | So soup is the safest dish |

The Leaderboard Challenge shows the same in percent for every ingredient (salt 110%, shrimp 100%; `041-leaderboard-result-fried-shrimp.jpg`). In Career this fine reading is missing for most of the game's life; a more detailed breakdown came on 2019-12-13, yet players still ask "too much or too little?".

## 6. Handling things

| Action | How it works |
|---|---|
| Take | Click with an empty hand. One item at a time, hot food not at all (without the perk Heat Proof Gloves) |
| Carry many | Hold a bowl, plate, tray or board and click the food: the pieces fly into it. The mouse wheel sets how many, Q switches between one kind and all kinds. If you walk while they fly, they miss |
| Put down | Click a free place. Things stay where they lie, for days |
| Throw | Middle mouse button. Weight and speed decide what breaks |
| Move by hand | Hold Shift: the thing follows the mouse in three directions, the right button turns it. Used to flip meat, tilt pans, shake food flat, hang a pan on a hook |
| Cut | Take the knife, click the food. The view moves close, a red dashed line shows the cut, one click cuts. To turn the food you must put the knife down. No weight is shown before the cut. Each food has a smallest piece: aim below it and the food rolls out from under the knife (fan wiki; older versions: red pepper 10 g, beef chuck 25 g). On 2026-03-27 cutting was rebuilt so that a piece weighs what its shape shows; soon after, the smallest piece went down for strawberry and scallion greens (4 to 2 g) and garlic (4 to 3 g) (Steam news, April 2026) |
| Season with powder | A red dot shows the place, one click is 1 g; E changes to 5 or 10 g |
| Pour | Hold the button and move the mouse to tilt. More tilt, faster flow. A tag counts the millilitres (`019-pouring-soup-with-live-amount.jpg`) |
| Small amounts | Ladles of 50 and 150 ml, pipette in steps of 5 and 10 ml up to 20 ml |
| Taste | E on a dish: you eat 7 ml and see what is in it |
| Bin | Click with a full vessel: it is emptied. Click with an empty one: the vessel itself is gone for good |
| Mix | Food processor or hand blender turns everything to liquid at once |

## 7. Heat

| Method | Tools | Remarks |
|---|---|---|
| Fry | Pan on the gas hob, or the big griddle | Pieces that lie on each other stay raw; the griddle holds no oil |
| Bake | Tray in the oven | You cannot see the state through the door without the perk Thermal Vision; an open door can knock the plate out of your hand |
| Grill | Grill pan or grill | Each side counts |
| Deep fry | Basket in the fryer, blue button lets the oil in and out | Small pieces fell through the basket in early versions |
| Boil | Pot on the hob, water from the tap or bottles | A soup in a pan counts as boiled too |
| Microwave | Button | No recipe asks for it; it can warm soup again; an egg explodes; guests joke that it "tasted like it was cooked in a microwave" |
| Fire | Blowtorch, burning boxes, blasts, Halloween candles | Really cooks: open fire counts as baking. Record hunters use it |

A bar on the label shows the state of each part: green means done, red means burnt (`018-pot-with-cooking-bars.jpg`). Food reaches 100 degrees Celsius after about 40 seconds. Hobs and ovens have only on and off, no heat levels (GameSkinny, 2019). Two skills make burning and cooling two to four times slower.

A steak, a potato and a pan of oil each keep their own temperature, content and colour. But the physics follow a script in places: a hot item held under water does not cool (N168, Chinese, 2020), butter and sugar turn into dough the moment they touch in the mixer, and blended food gets one flat colour.

## 8. Physics

- Everything has weight, falls, rolls and pushes: plates, lemons, knives, gas bottles, screens.
- Plates, jars, bottles, windows, screens and air units break. Shards lie about until you pick them up or sweep them.
- Liquids spill, stain, mix colour and taste, and run through the room as marks on floor and walls.
- Fire spreads from boxes, oil and torches; ceiling sprinklers go on by themselves; an extinguisher hangs on the wall.
- Gas bottles, firecrackers and the torch explode when heated. A blast throws loose things through the room and leaves soot.
- Fire does not hurt you. You cannot die.
- Equipment wears out: dirt and rust show it, a price in percent tells it. An oven works without its door.
- Known weak points: round food rolls away, small pieces sink through trays and floors, food flies off when a plate is taken, a turned pan throws its content. `025-burger-that-falls-apart.jpg` shows a normal end of a burger. Skewers in three sizes were added on 2020-04-24 to hold burgers together, a marker for the landing place and a key for a perfect flip in March 2023, an automatic cutter that divides into 2, 3 or 5 parts in May 2026.

## 9. Time

- Real seconds for heat, a faster clock for the day.
- Kitchen timers are real objects: take one, set it in steps of 10 seconds, it rings on until you pick it up (`017-kitchen-timer.jpg`).
- Perks bend time: slow motion while cutting, one extra minute for all orders once a day, or one clock set back once a day.

## 10. Perks and skills in play

Perks are single strong abilities (18 of them, at most 8 in one career, fixed once chosen: `042-choose-one-perk.jpg`). Skills are 24 quiet bonuses with three steps each. Players name as the most useful: Steady Hands (food stands still while you cut), Heat Proof Gloves (turn hot meat by hand), Unbreakable Plates, Thermal Vision, Time Enhancer. Critics of the design say that the perks repair faults the game made itself. All of them are listed in `02-content.md`.

## 11. Other players

- The game is for one person. There is no co-op, although about 8% of the positive and 2% of the negative reviews ask for it.
- In December 2021 the studio gave out **Poltergeist**, a free test with 2 to 4 players as ghosts in the Classic kitchen, sandbox and leaderboard only. Players could not touch each other's things; food went over by a table in the middle. It stayed a test. The second game (2026) is built around co-op.
- Online exist only the world lists of the Leaderboard Challenge and the Cooking Challenge packs.

## 12. The first 15 minutes, step by step

Career, Classic kitchen, with the introduction (from pictures of the Switch version, two press reviews and the fan wiki):

1. **Minute 0.** Main menu, choose Career and the Classic kitchen. The Modern kitchen has no introduction.
2. **Minute 1.** You stand in a dirty, broken kitchen. The owner, a woman in a round portrait at the top, greets you: the business is failing, you must save it. An orange cloud of sparks on the floor and a list at the left say where to go.
3. **Minute 2.** Find the old mobile phone. Point it at the rusty gas cooker and choose one of several repair companies; they differ in price and speed, the owner advises a fast one (`007-tutorial-broken-cooker.jpg`).
4. **Minutes 3 to 6.** Buy things from the cardboard boxes: first a blender, then other tools, then spices, then liquids. At each step the money is set to a fixed sum, so you cannot get stuck.
5. **Minute 7.** The first order. A window explains bell, screens and clocks (`008-tutorial-first-order-window.jpg`). The dish is Baked Trout: buy the trout in the refrigerator, season with pepper, thyme and dill, 5 g each, lay it on a tray, bake 90 seconds, dust with horseradish, add lemon quarters and 6 g of parsley.
6. **Minutes 8 to 12.** An old friend of the owner, a grey-haired cook, talks you through it. Everything must be done exactly as he says and in his order. On this first day time cannot run out.
7. **Minutes 12 to 14.** Serve, read the first marks. One reviewer dropped the hot trout, could not pick it up, and the cook went on talking as if all were well.
8. **Minute 15.** End of the first day: laptop, first points, first perk. On day two follow salmon steak with boiled potatoes and tomato soup; from now on clock and fame are real. On day three the mentor is gone.

What remains in mind is phoning, shopping and waiting for windows, not cooking. Of all players on Steam 76% have ever served a dish, 54% have got one five-star dish in Career, 36% the first fame star, and only 30% have finished the introduction (Steam achievements, 2026-12-25).

## 13. The rules of the add-ons and extra modes

### Food Network (contest)
Set the time and the number of stars with two sliders. Orders for 30 new dishes come one by one in a television studio; their marks give stars. More stars are hidden behind doors, among the cardboard audience and inside equipment you break. A desk with buttons lets the audience clap, laugh or boo (`078-studio-console-and-hidden-star.jpg`).

### Cakes and Cookies (bakery)
- No clock for orders and hardly any punishment. You decide what to bake and put it on the stands at the window; passers-by buy at the end of the day.
- Three phases: dough, baking, decorating. Decorating has seven steps, shown in a bar at the top: fill, ice, stack layers, sprinkle, pipe cream, place fruit and figures, take a photo (`054-bobo-the-doughnut-mascot.jpg`). Each step may be skipped, but only in this order. The kneading machine has three heads; the ratio of flour, eggs, fat and sugar decides which dough it becomes, unknown mixes are called "Homemade".
- **Hashtags are the customers.** Every ingredient, tin and figure gives points to tags such as #sweet, #vegan or #sea. The phone names five tags of the day. The better your cake fits them, the more score and sales; a photo of the cake counts extra. The goal is place 1 in the ranking.
- Special orders come by message with name, size, taste, diet, shape, number of tiers and pick-up time.

### Pizza
- You ring the bell yourself when you want an order, up to five at once. The day does not end until you click the clock, so preparation is endless. Many players call this the best mode.
- Three rooms: cellar store, preparation room with machines, baking room with the wood oven. No knife: mixer, food processor, cutter and grater do the work into steel boxes, which hang in a long drawer that slides through the wall.
- Lay the pizza from above: roll the dough, draw the sauce in a spiral, scatter cheese and toppings while a list counts grams (`062-spreading-marinara-sauce.jpg`, `063-pizza-toppings-with-list.jpg`).
- Feed the oven: about three logs reach the green zone, five are the upper limit, one log burns down per minute.
- Marks in five groups with gold, silver and bronze: dough, sauce, cheese, toppings, time (under 10, 20 or 30 minutes).
- Quests in three lines (speed, volume, quality) and an experience bar unlock ingredients; a recipe opens when you own all its ingredients.

### Shelter
- A story in a bunker 46 years after a nuclear war. By day you cook, hunt and plant, after 18:00 a caravan buys your dishes and sells goods.
- Hunting: climb the ladder to the deck, use the fixed rifle, shoot rats, armadillos and vultures; keep an eye on their numbers. You never walk into the desert.
- Planting: seedling, soil, 100 ml of any liquid, lamp. Ready the next day. Forgotten plants can become monsters that you must shoot or cut.
- Every dish has a radiation number; each settlement wants another range and another favourite food (`074-shelter-map-of-sector-12.jpg`).
- Quests of four settlements give recipes, parts for the rifle and parts for the radio tower. After the end you can go on.

### Sushi
- Prepare from 10:00, open 12:00 to 18:00, clean and prepare until 20:00.
- Guests are visible for the first time. Two seats order by a bubble, two places are for boards you put out freely for passers-by.
- Work follows a fixed line with a step bar: nori, rice, filling, roll, cut at the green line (`083-futomaki-with-step-bar.jpg`, `084-cutting-the-sushi-roll.jpg`). Fish is bought by phone from fishermen who unlock with your level.
- New recipes come partly from a random machine called "Gotcha! Recipes", paid with points earned in play. **Not for ours** (random box); clean replacement: let the player choose one of three recipes, or give a known recipe for a known task.

### BBQ
- A yard at dusk with a charcoal grill, a gas grill, fryers and glass refrigerators where meat rests (`089-bbq-yard-from-above.jpg`). There is no knife, on purpose: "focus on grill not cutting" (Steam news, 2025-10-10).
- Meat has four values: doneness, tenderness, crispiness, aroma (`087-brisket-on-the-grill-with-values.jpg`). Rubs, glazes, fire and wrapping in paper with rest in the refrigerator change them. Light the charcoal in a chimney and spread it with a scoop.
- Ready goods such as fries and onion rings only need the fryer.

### SUPERHOT
Time moves only when you move. Red glass men come into the white kitchen and throw things while you cook a dish against the clock (`033-superhot-mode.jpg`).

### Winter Holidays
Choose guests with favourite and hated foods, prepare within a set time, feed up to eight cardboard guests at one table (`031-winter-holiday-guests.jpg`).

### Chaos Tool
A free toy gun for the sandbox with modes for floating, growing, copying, swapping, shock wave, firecrackers and shooting any object (`037-chaos-tool-gravity-beam.jpg`). A game in which it was used can no longer be saved (fan wiki).

### Small games
- **Golden Knife** (March 2023): vegetables fly up, cut them, do not hit the firecracker.
- **Pretzel Challenge** (March 2026): a Bavarian television show, cut things into two equal halves, the scale decides.
- **Cooking Challenge** (since May 2025): packs of recipes with world lists.
- **Darts:** a board on the wall takes knives, with slow motion when you hit.
- **Easter eggs** (April 2025): find six painted eggs.

## 14. How players beat the system

Good to know, because these tricks show where the rules are weak:

1. **Soup for days.** Three litres of a simple soup made before opening, served within ten seconds each: about 20 orders a day and the best income. Nothing spoils, reheating costs nothing.
2. **Prepare everything.** Lemon quarters with parsley on plates, seasoned meat in rows, a pot of salted water for potatoes that is never changed. For one Japanese reviewer half of the real play is preparation.
3. **Few recipes.** Keep the menu small, buy the harder version of dishes you know.
4. **Hold back** the last dish so that no new order comes.
5. **Stand still** and click the food with the plate in hand: the game lays it down for you and nothing breaks.
6. **Skip steps** the judge does not see: garlic sauce without garlic passed in 2020.
7. **Fire as an oven** for world records.
8. **A soup that looks burnt is not.** Its bar may run deep into the red without any loss of marks (fan wiki).

## 15. How the game teaches

| Means | What works | What fails |
|---|---|---|
| First days with two talking portraits and a check list | A clear next step, coloured marks on the floor | Strict order, no answer to mistakes, stuck when a step does not register (reports from 2019 to 2026, for example blending the tomato soup) |
| Cooking School, six lessons of a few minutes each | Taught by a cook modelled on a famous angry television chef, jokes on the way; can be repeated | On consoles one never learns which button cuts; the last lesson is "a rushed tour" (TheXboxHub); 33% of players finished one lesson (Steam, 2026-12-25), about 18% all of them (RAWG copy of the list, date unknown) |
| Recipes | Every number is written down | Words such as "chunks" are not explained; the heating time of each side is missing in some |
| Loading tips and paper notes | Dry humour | Tips vanish too soon |
| Videos on the phone in later add-ons | Short, show the hand work | In the first weeks of Sushi they could not be paused and the clock ran on |

What nobody teaches: the red border means nearly burnt; liquids go in the bin and not in the sink; the pipette and the automatic cutter exist; perks cannot be changed later.

## 16. Tension, laughter, satisfaction

**Tension**
- Three orders with three clocks while the oven hides its state behind a closed door.
- Carrying a finished plate past an open oven door.
- Tilting a bottle for exactly 10 ml.
- The day after the fame bar is full: the critic's order looks like any other but decides about the star.

**Laughter**
- The food critic gets the salmon that lay beside the mop for days and only misses a little salt.
- A gas bottle in the deep fryer, a fire extinguisher in the oven although a yellow note on the door says never to do it again.
- A tomato knocks a screen from the ceiling.
- "Cooking time: one and a half minutes. Getting the food from the floor back onto the plate: 6 hours" (review, translated).

**Satisfaction**
- The run of ticks: flavors perfect, technique perfect, temperature perfect.
- Seeing one's own progress: soup in 20 minutes on the first evening, in under 2 after a week.
- A tidy row of prepared plates before the bell.
- The sizzle when cold meat touches the hot griddle.
- In Cakes and Pizza: one's own work in a photo frame or sliding into the glowing oven.
