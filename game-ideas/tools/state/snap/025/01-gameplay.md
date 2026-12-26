# Espresso Tycoon: gameplay

## 1. The game in one look

You look down on one cafe. Guests walk in from the street, queue at a single till, order one drink (and sometimes a snack), sit down or leave with a paper cup, and leave a remark. You don't make the coffee yourself: you design the drink, the room, the prices, the shifts and the stock, and you clean up what goes wrong. (One player regrets exactly that: too little is done by hand, P472.)

**What the player does all day**

| Verb | How | Why |
|---|---|---|
| Design a drink | Cup editor in five steps | Each group of guests wants something else |
| Set prices | Chalk board, plus and minus | Income against complaints |
| Order goods | List with quality stars, normal or instant delivery | Without milk no latte, without coffee no shop |
| Collect boxes | Click the parcel that a drone drops | Goods count only after the click |
| Hire, schedule, train, pay | Staff list, bar chart of 24 hours, wage slider | Speed, taste, no resignations |
| Decorate | Free placing from a bar of about 1,000 objects | Style points multiply every price |
| Clean, water, repair | Click cup, plant or machine | Bad remarks otherwise; later done by staff |
| Read guests | Click a person | The text says what is wrong |
| Research | Tick kinds, set money per day | New objects and ingredients |
| Advertise | Medium, target group, length | More guests |
| Accept or refuse challenges | Card at the lower right | Money or rating, with a penalty |

## 2. Time

- A day has 24 hours and the shop can run round the clock. Weeks and days are shown in the top bar ("Week 1 Day 1, 7:22AM").
- A day takes about 5 minutes at normal speed (own calculation from N172: 25 days took 65 minutes at the fast speed, called double). Three buttons: pause, play, fast. One player speaks of four times the speed at launch (P159); the final factor was not found.
- **Active pause.** While time stands still you may build, buy, design drinks and change prices. A tab "Time Paused" and a gold frame show it. SECTOR.sk names this as the reason why the game never stresses (2023-08-02).
- **Skip.** If no barista is on duty, a window asks whether you want to jump to the start of the next shift (`073-underwater-skip-dialog.jpg`). During a skip nobody cleans, but thieves don't come either (N13).
- There are **no opening hours** (N13, P66, P563). Without a barista the shop is closed in practice; guests who sit inside stay. A "close" button throws them out, and they leave bad remarks (N13).
- Day and night change the light but no rule was found that says who comes at what hour, except a player's statement that certain drinks are bought at certain times (N178) and the tab "Neighborhood" in the customer window (its content: not found; looked in reviews, news, press and pictures).
- Many players run only one long day shift, about 6 in the morning to 5 in the afternoon, and skip the night, because goods arrive while they skip (P668).

## 3. Winning, losing, difficulty

**Win a mission:** all goals on the mission card are fulfilled (list in `02-content.md`). A window with praise and a gift of money opens; then "back to menu", "continue playing" or "go to next mission" (`020-mission-complete-window.jpg`). You may stay in the finished shop as long as you like.

**Lose:** cash falls to **minus $500**: bankruptcy (GamesCreed, 2023-06-15; P461). In Tokyo you also lose when **two weeks** are over. A warning before bankruptcy was shown in the alpha version (Steam news 2021-05-07); whether the final game warns: not found.

**A trap:** with negative cash you can't buy goods, but wages go on, so a shop in debt can slide to minus $500 with nothing left to do (P461). The makers' own tip is to buy cheap decorations with many style points early (developer's answer to N87).

**Difficulty:** missions 1 to 9 have no time limit and are called easy to moderate; mission 10 is a jump, because it starts with a debt of $2,000 and the high interest of 20 % a day, and has a clock (P604, P633, N46, N61). In the sandbox you choose the level (seen: "Hard"; players name normal, hard, very hard and hardcore). The level mostly lowers the price factor, so it makes the game slower rather than harder (P12, P231). With $1,500 at the start, "hard" and "very hard" are called impossible (P369).

## 4. The guest, step by step

1. **On the street.** People walk past; how many come in depends above all on the **rating** ("the higher your rating, the more customers will visit your coffee shop", tip on the mission screen) and on advertising. About 20 to 25 guests are in the shop at once at most, no matter how much you advertise (P288, P479).
2. **In the queue.** There is one till and one queue. A round face over each head works as a gauge: full green on arrival, the colour sinks while the guest waits, and the rest turns red (`095-siberia-train-from-above.jpg`). Long waiting makes the later remark worse.
3. **Ordering.** The guest looks for the drink on the board that fits the taste of the group best. A chalk-white speech box on black shows the order in the words you wrote, for example "TOURISTS TRAP TO GO" or "GOOD COFFEE + CHERRY CUPCAKE!". If only a middling drink is there, a cloud says "IT'S NOT MY FAVORITE COFFEE...". If nothing fits, or the price is too high, the guest leaves and the rating falls.
   - A drink that meets a group's wants to 100 % is always bought unless it is far too dear (P929).
   - With several half-fitting drinks there is still a chance that a guest says he is not in the mood for them today and complains (P929). So strange but "correct" recipes beat honest coffee.
4. **Making.** The barista makes the drink; the time is shown in the editor (seen: 59 seconds to 1 minute 33 seconds) and falls with skill Speed and a better machine.
5. **Sitting.** Guests with a cup look for a free, reachable chair with a table in reach. No chair, a chair that can't be reached or a table too far away brings a note and bad remarks. Reserved chairs can't be sold or moved ("customer has reserved this space", P583). Businessmen prefer paper cups to go (Steam news 2023-04-05).
6. **Remark.** Up to six short lines judge single things one by one: coffee skill of the barista, machine, price, quality of the goods, style, music, air conditioning, cleanliness, repetition. Each line is marked positive, neutral or negative.
7. **Leaving.** Cups and napkins stay on the table or floor as rubbish; a green bin icon marks the spot, and the counter in the top bar goes up.

**Sentences seen in the game** (useful to see how a guest "explains" the rules):

| Mark | Sentence | Rule behind it |
|---|---|---|
| Positive | "They use great quality ingredients here!" | star quality of goods |
| Positive | "The price of sss is very affordable!" (sss is the name of the player's own drink, picture `050`) | margin |
| Positive | "I love the style of this place!" | style points, taste of the group |
| Neutral | "This barista could improve his Coffee skills." | staff skill |
| Neutral | "Eventually I decided to order Espresso, although it's not my favorite." | drink fits only partly |
| Neutral | "The music here could be better, but Soundtrack is fine." | jukebox |
| Neutral | "They could clean up more often here." | rubbish |
| Negative | "The air-conditioning here doesn't work!" | broken or missing comfort |
| Negative | "The decor here has too many repetitive elements." | more than about 10 of the same object (P668) |

(Read from `050-customer-info-tourist-remarks.jpg`, `051-customer-info-prologue-discount.jpg` and an older store picture.)

**What you can do to a single guest:** follow with the camera, or offer a $10 discount, which turns the visit into a positive remark. The number per day grows with the golden beans (seen: 3, 5 and 15 a day).

**Differences between groups** (players' observations): businessmen, hipsters and tourists complain least about prices; seniors and students most (P668, N6). Kids buy nothing that contains caffeine (Steam news 2023-05-06).

**What guests do not do:** they don't look at or use single objects, don't talk to each other in a way that matters, don't come as friends or families, and never become regulars. "The customers' movements are extremely simple" (translated from Japanese) is one of the complaints in N13.

## 5. Wants and fashions

Each of the eight groups has a hidden list of wants **per place**. The list stays the same as long as you stay there; in the next place it is new (P604, P965). Hovering over the group in the editor shows it.

A list has about three to six lines out of these kinds (all seen in pictures or reviews):

| Kind | Steps seen |
|---|---|
| Temperature | Very Cold 0 to 10 degrees, Warm 30 to 49 degrees, and more |
| Calories | Very Low under 50, low, ... Very High from 350 kcal |
| Caffeine | Low 50 to 99 mg, up to a limit such as 300 mg |
| Size | Medium 100 to 200 ml, Large 250 to 299 ml, Extra Large from 300 ml |
| Number of different layers | for example Many, 5 or more |
| A liked ingredient | Cold Brew, Peanut Ice Cream, Light Mayonnaise |
| A liked topping or kind of topping | Waffle Roll; kind "Base" (cream) |
| Latte art | yes, or one pattern such as Leaf or Rosette |

**Fashion ("temporal trend")** from mission 5 on: one more line per group that changes often, for one or two groups at a time, "every few days" (P377) to "nearly daily" (P965).

**The bar of each group** shows how well the drink fits:

| Colour | Meaning |
|---|---|
| Red | will hardly be bought |
| Yellow | second choice, "also drinks" |
| Green | wants met, first choice |
| Sky blue | wants met **and** the fashion followed: "You will get a tip for each sold cup" (`097-tooltip-hipsters-tip.jpg`) |

Examples:
- Seniors: latte art Rosette, 30 to 49 degrees, at least 350 kcal, at least five layers; fashion 250 to 299 ml (`039-tooltip-seniors-wants.jpg`).
- Businessmen: under 50 kcal, cold brew, at least 300 ml, latte art Leaf; fashion 50 to 99 mg caffeine (`040-latte-art-leaf-businessmen.jpg`).
- Hipsters: 0 to 10 degrees, waffle roll, cream, at least 350 kcal, peanut ice cream; fashion 100 to 200 ml.

**What follows from it.** One fitting drink per group is enough, eight in all; nothing is gained by a ninth (P604, P791, P684). The cheapest answer to a list is often water or ice plus 1 to 25 ml of the liked thing: 10 ml of mayonnaise, 280 ml of ice and 10 ml of coffee made the tourists happy (P965). Some lists contradict each other, such as very low calories with five layers and cream (N23, P288). Players find this both the funniest and the most annoying rule of the game.

## 6. The cup editor

Five tabs in a row: Cup Selection, Coffee Layers, Latte Art, Toppings, Summary.

1. **Cup:** size and shape. Sizes 100, 300 and 400 ml in few shapes (GamesCreed, 2023-06-15); also tumblers to go (P556).
2. **Layers:** click an ingredient, drag its slider. Layers can be moved since update 4. Seen maximum for espresso: 105 ml.
3. **Latte art:** only with steamed milk or milk foam on top and a machine with a frother. Ready patterns, or draw your own: brush size, liquid fade, reset; left mouse button pours milk, right button draws patterns (developer's answer P139). Own picture files can be used (see `07-controls-and-interface.md`).
4. **Toppings:** several forms of cream, fruit, sprinkles, garnish on the rim, sweets on the saucer. A click drops the fruit at random, dragging puts it exactly; "Rotate Cup" turns the cup.
5. **Summary:** time, cost, calories, caffeine, temperature, volume, strength, allergens, "for kids" yes or no, list of goods needed. Allergens are only shown; guests with allergies were planned in 2021 (an early customer window on ModDB has a line "Allergies"), and no review, guide or picture of the final game shows an effect (guess: none).

Every change moves the numbers and the eight bars at once. Known measures:

| Drink (picture) | Contents | Time | Cost | kcal | Caffeine | Temp. | Volume |
|---|---|---|---|---|---|---|---|
| "Good Coffee" (038) | espresso 105, raspberry syrup 15, steamed oat milk 169, cream, raspberries, chocolate, wafer, macaroon | 1:02 | $4.45 | 350 | 222 mg | 68 | 289 ml |
| "Hipster Cool" (046) | espresso 105, cold brew 50, hot milk 120, light mayonnaise 25 | 0:59 | $3.03 | 86 | 384 mg | 72 | 300 ml |
| "So Delicious Coffee!" (047) | espresso 105, dark chocolate syrup 15, peanut ice cream 100, milk 180, cream, pistachio | 1:10 | $5.27 | 932 | 222 mg | 46 | 400 ml |
| Giant cream drink (044) | syrup, nougat ice cream, honey, toffee and more | 1:33 | $12.99 | 750 | 105 mg | 16 | 295 ml |

Own calculation from these: espresso has about 2.1 mg caffeine per ml, cold brew about 3.2 mg.

## 7. Menu and price

- The menu is a chalk board: name, margin, price (`048-menu-blackboard.jpg`). You change the margin in small steps; the price follows from the cost of the goods.
- The place on the board is limited: slots open with the golden beans (up to 20, in the sandbox 50 since update 5).
- Hovering over a drink shows how many cups the stock allows. Red name = something is missing.
- The guest pays **price x factor**. A drink for $5 brings $50 at factor 10 (P143). So the cost of goods soon stops to matter; a cup at $2.50 can bring $25 (N179).

## 8. Style points: the engine

Every object has style points. Their sum gives the price factor. Values read from the top bar of many pictures:

| Style points | Factor |
|---|---|
| 0 to 7 | x2 |
| 26 to 29 | x4 |
| 79 | x6 |
| 98 to 118 | x8 |
| 147 to 199 | x10 |
| 230 to 444 | x12 |
| from about 513 (seen up to 1,810) | x15 |

In some sandboxes the factor is exactly double (26 points x8, 314 x24, 973 and 1,045 x30). Guess: the easier difficulty doubles it. Steps between the seen values are unknown.

- The best painting gives 15 points, the best plant 5, a certain coffin table 6, a napkin holder little but at a tiny price (P400, P490, P508). Plants also cost water and cleaning time.
- So the strongest play is ugly: 20 to 30 paintings on one wall (P562), stacks of small books (P143), napkin holders everywhere (P508, P848).
- More than about ten of the same object lowers the rating (P668).
- Selling an object takes its points away.

## 9. Rating and golden beans

**Rating** (heart) is a sum of points, not a share: good remarks add, bad remarks take away. Seen values reach from 2 on the first morning to 67,786 in week 10 of a sandbox (`036-rome-from-above.jpg`). It draws guests. Challenges can add or cost it in large steps (+165 / -170).

**Golden beans** (one to five) are the level of the shop. Each bean asks for several things at once: rating, sales, style points, trained staff (SECTOR.sk, 2023-08-02). The exact numbers per bean: not found (looked in guides, news, reviews and pictures). A bean is never lost. It gives money (more with each bean) and opens rules:

| Bean | Opens | Source |
|---|---|---|
| 2 | research | Steam news 2022-07-09 (demo) |
| 3 | challenges; bathroom | P316; N128 |
| 4 | manager; thieves in the sandbox | Steam news 2023-10-06; N13 |
| more beans | more menu slots, more discounts a day, new kinds of staff | gamepretty achievement guide |

The higher the level, the stricter the guests: they then expect better goods, a toilet, air conditioning (developer's answer P316; N172).

## 10. Goods

- Three parts: coffee beans, ingredients, cleaning and toilet goods. Each ingredient comes in **four qualities** (no star to three stars) under joke brand names such as "Mehspresso", "Just Milk", "Match or Mitch?" and "Simple Water Filter".
- One order is a number of packs (10, later up to 25). **Normal delivery** takes about three hours (P848), **instant** costs much more.
- A drone drops the box in front of the shop; under the sea a small submarine brings it; on the train a drone follows. You must click the box.
- **Priority:** if you own two qualities of the same thing, you decide which is used first. If the first one runs out, a barista may stand idle although the second is there (P1011).
- When something runs low, a card "Order suggestions" opens at the left with one-click buttons.
- Plants are watered with the water you bought for coffee (P400, P1011).
- Better quality brings better remarks, not a higher price (N172).
- There is no shelf life (planned in 2021, dropped).

## 11. Staff

| Job | From | Does | Skills |
|---|---|---|---|
| Barista | mission 1 | takes orders at the till, makes drinks | Coffee, Milk, Art, Speed |
| Cleaner | between mission 2 and 5 (exact mission not found) | cups, napkins, floor, plants, toilet | one level; even "Legendary" ones are called slow (P53) |
| Security guard | mission 6 | stops thieves | one level |
| Handyman | mission 7 | repairs furniture and machine, pays electricity and internet bills (update 2) | one level |
| Manager | mission 7, 4 beans (update 8) | orders missing goods with instant delivery, also for new recipes | trainable |

- **Skill steps:** Poor, Fine, Good, Very good, Legendary. **Training** takes 18 hours and costs from $60 (Poor to Fine) over $240 to $320 (Good to Very good) to $400 (to Legendary) per skill (`052-employees-window.jpg`).
- **Shift:** each person offers a length of 6 to 12 hours. The Schedule window shows bars over 24 hours; you drag them. In the sandbox the first person of each job may work 24 hours.
- **Wage:** seen $43 to $50 a day at the start. Trained people ask for more again and again: 400 a day on day 25 for a fully trained barista (P835), 190 for a cleaner after three weeks (P842). No upper end is known; the usual answer is to fire everybody and hire new ones (P662, P987).
- **Mood:** wage, hours, training, atmosphere. "Today's thoughts" says it in words. Unhappy people quit. A random event that made people quit was removed in update 4.
- **Who does what at the bar:** with two baristas one takes orders and one makes drinks; the best machine allows three (two making). One machine and one till per shop, always (developer's answers P35, P151). The coffee output is therefore the bottleneck of the whole shop (P88).
- Wage and hours can't be changed while the person is working (N29, N109, P834).

## 12. Machine, snacks, wear

- **Four coffee machines.** Each has stars for quality and speed, a frother or not, a number of barista places and a state of repair. Number 2 costs $300 (quality 1 of 3, speed 2 of 3, frother, 2 places); the best costs $2,999 (`053-coffee-machines-window.jpg`, `056-finances-prologue-loan.jpg`). The first one has no frother, so no latte.
- **Snacks** (from mission 4) are placed one by one on the shelf like decoration. A tick box refills them automatically. They sell along with drinks and bring much: in Rome $1,650 to $1,750 a day beside $4,100 to $5,100 from coffee (`055-finances-rome.jpg`).
- **Wear:** chairs, tables and the machine lose condition; below about half a warning sign appears (P929). A repair is several clicks of $5 each (P1011). Handymen do it later.
- **Plants** need water, the toilet needs soap and paper.

## 13. Comfort of the place

| Thing | From | Rule |
|---|---|---|
| Bathroom | mission 6 | opens with a payment; without it bad remarks at higher levels; needs soap and paper; can't be decorated (N172) |
| Pets | mission 6 | allow or forbid dogs and cats; a bowl of water brings good remarks; animals sometimes block the way (N27) |
| Air conditioning | mission 9 | four needed there; costs electricity |
| Wi-Fi and sockets | mission 10 | techies want them; eight sockets needed; monthly bills |
| Music | jukebox or radio | choose country, rock, techno and more; guests judge it |

Until update 2 every bill was paid by hand, object by object, which players hated (N8, N18, P59); now a handyman does it.

## 14. Research, advertising, loans

- **Research** (mission 5): two lists, decoration and drinks. You tick what kinds you want and set the money per day; $100 a day finds 8.3 objects a day. You can't choose the exact object.
- **Advertising** (mission 6): choose medium, target group and duration. Radio and television are dear and strong (SECTOR.sk). Guests who come because of it are marked. A second order during a running campaign adds to it instead of making it longer (N13).
- **Loan** (mission 8; the rule is taught in Sydney): 8 % interest per day, in Tokyo 20 %. **Not for ours:** interest. Clean replacement: a supplier who delivers now and is paid by a fixed date without extra, or a sponsor who asks for a favour (ten free cups for the school).

## 15. Challenges, events, thieves

- **Challenge card:** every 7 to 9 minutes (P231). Examples: sell 9 coffees with espresso for +$850 or -$450; sell 9 with chocolate syrup for +165 or -170 rating; own 11 cabinets; own 15 tables; play one kind of music for hours; run a television advertisement; research something. You can accept, refuse or hide it. Rewards grow with the rating without a limit, which breaks the economy late (P231).
- **Random events,** good and bad: a health inspector fines you although the shop is clean (N18, N23, P842), a barista spills coffee over a guest, somebody is ill, a prize such as "Worst ingredients in town". In the sandbox they can be switched off.
- **Thieves** come from mission 6 on, by day as well, and carry off even a jukebox or a sofa. A short film shows the theft, because in tests people missed the note. Guards lower the risk but fail often (P649, P764). Update 2 made thieves rarer and less choosy.

## 16. Rules that belong to one place

| Place | Rule |
|---|---|
| Cape Town | no walls and no roof, so no pictures and no air conditioning; a chest with $1,000 was hidden in the demo |
| Siberia | the train moves only with coal that you buy; 2,500 km is the goal; the room is a corridor |
| London | first thieves, first toilet, first pets |
| Mexico City | eleven named works of art must be bought |
| Sydney | submarines instead of drones; sea animals can be clicked and tell a story; awareness billboards |
| Los Angeles | heat: cold drinks and air conditioning |
| Tokyo | two floors with stairs, bills for internet and power, two-week clock |
| Moon | supply by an adapted delivery (update 7); no mission |

## 17. The first 15 minutes, step by step

(From `015-first-minute-kim-speaks.jpg`, `014-create-your-brand-truck.jpg`, `018-customer-info-dana-mulder.jpg`, NoobFeed and reviews; the order of steps 4 to 7 is partly a guess.)

1. **0:00** Desk with a mission card: "Pimp My Coffee Truck", a story of five lines, goal "sell 5 coffees", button "Start Mission". A tick box offers story and help or neither.
2. **0:30** Loading picture with a joke line, then the park: truck, fountain, string of bulbs. $1,500, week 1 day 1, 7:22 in the morning, nearly all buttons grey. Kim greets the winner of the contest; the text appears letter by letter with her voice.
3. **1:00** "Create your Brand": logo, name, font, colour. The truck changes colour while you click.
4. **3:00** Tutorial cards with "Show me how..." and golden arrows: order coffee and water, collect the box from the drone, open the shop.
5. **5:00** First guests order Americano or Espresso (the only two drinks). Cups pile up on the tables: click them away.
6. **7:00** Kim introduces the student Dana Mulder: click a guest, read the remarks. Three groups are explained.
7. **9:00** Put down pallets, deck chairs, lamps and plants; the style number and the price factor rise for the first time.
8. **12:00** Somewhere in this mission a short film shows a pigeon that drinks hot coffee from the counter and then moonwalks and spins (P263, N83, P937). After the fifth coffee: music, praise, a gift of money, next city.
9. **13:00** New York: an empty brick cafe, a famous guitar player to be won, the first employee to be hired.

## 18. How the game teaches

- **One system per mission** (table in `03-progression-and-economy.md`). A player: "Instead of being dumped with a million different things to keep track of..., you progress in the missions a little at a time." (P30, 42 helpful votes)
- **Card with task, one line of instruction, "Show me how...", tick list, golden arrow** (`019-tutorial-card-buy-machine.jpg`). The help never does the step for you.
- **The goal asks for what was just taught:** ten latte arts right after the milk frother.
- **Guests explain mistakes in words.**
- Weak: the tutorial locks buttons until you obey; whoever breaks the order could make a mission unsolvable (P286, mended in update 3). It can lead you into spending too much (P665). The manager is never explained (P556).

## 19. What creates tension, laughter, satisfaction

**Tension:** the queue turns red while the milk is out and the drone is two hours away; a note says a thief has struck on day 1 of London while the till holds $16.97 (`068-cat-outline-and-robbery-note.jpg`); in Tokyo the interest alone takes about $400 a day (P633) while the calendar runs.

**Laughter:** a line of serious businessmen drinks ice water with mayonnaise; the board says what you typed ("Strawberry hell", "Simple Water"); the dancing pigeon; a prize for the worst ingredients.

**Satisfaction:** the bar jumps to blue; the factor steps from x8 to x10; the corner you furnished fills with people; a drink you drew stands on a stranger's table.

## 20. How good players play (and why it is dull later)

1. Buy the cheapest objects with style points first, no comfort before the first bean (developer's tip, N87).
2. Make one 100 % drink per group with as little of everything as possible.
3. Take every challenge that asks for drinks you sell anyway.
4. Tables and chairs beyond the first ones aren't needed; sell to go (P664).
5. Snacks as early as possible, automatic refill on.
6. Two baristas in turns, train Speed and Coffee; later handyman, cleaners, two managers.
7. Then put time on fast. "It then becomes a well-oiled machine that only requires maintaining supply." (P583, 54 helpful votes) After about 28 game days nothing new comes (N109).
