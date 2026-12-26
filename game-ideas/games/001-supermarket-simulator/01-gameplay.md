# Supermarket Simulator: Gameplay

How the whole game works, rule by rule, up to version 1.7.4 (22 December 2026). Where a rule was different earlier, the date of the change is given. Codes such as N242 or P111 are review numbers (N = not recommended, P = recommended; full list in `_work/reviews`). "News" means the official Steam posts.

## 1. The idea in one paragraph

You are the owner and, at first, the only worker of a tiny empty corner shop. You see through your own eyes. You order goods on a computer, carry the boxes in with your own arms, put every piece on a shelf, set every price by hand, turn the sign on the door, scan, take money, give change, close, look at the day's result and do it again. Each day pays a little, the money buys more goods, more space and later helpers, who take the work off you piece by piece. There is no end, no enemy and no story; the pull is "one more day".

## 2. The three loops

| Loop | What happens | What pulls the player on |
|---|---|---|
| **One minute** | see an empty place, fetch the box, hold the button, twelve pieces hop into rows, throw the box into the bin; or: scan six things, take the note, count the change | the small tidy result, the sound of the scanner, the empty counter |
| **Ten minutes (one day)** | order, fill, set prices, open, serve, refill, close, read the result page | the money at the end: what can I buy now? |
| **Whole game** | new licence, new shelf, new room, new helper, new look of the shop; from 6 goods to 186, from one worker to about twenty helpers (6 cashiers, 6 restockers, 3 cleaners, 2 guards, 2 couriers and some customer helpers) | the next locked card is always visible, with level and price |

The game never pushes with a deadline. All pressure comes from customers who are already standing there.

## 3. One day, step by step

| Time in the game | What the player does | What runs by itself |
|---|---|---|
| **Before opening (8:00)** | bills, orders, filling, prices, building, painting, driving. **Time stands still** until the door sign is turned (Famitsu 2026-02-24, P156). The player decides how long this lasts: 5 minutes at the start, 15 to 30 later (N338, N61) | restockers work from the storage |
| **Turn the sign** | the neon sign changes from CLOSED to OPEN; the clock starts | customers begin to come |
| **8:00 to 21:00** | till, refilling, new orders (delivered at once; after 21:00 no more orders, N203), cleaning, thieves, online orders, bulk offers | cashiers, restockers, cleaners, guard |
| **21:00** | the clock stops; no new customers; those inside may finish (`018-last-customers-after-nine.jpg`) | |
| **End the day** | a line at the bottom offers to end the day; the player may still tidy and refill as long as he likes | |
| **Result page** | customers served, not found, too dear, too little change; store points; income, goods, wages, rent, bills, profit, balance (`010-day-one-result-page.jpg`); a tap anywhere skips the counting animation (since 2024-10-04) | game saves by itself |

- The 13 game hours take **about 7 to 10 real minutes** (7: P123, June 2024; 10: N338, January 2025). With filling, one day takes 20 to 30 real minutes in a large shop (N338: 25; N569: 30).
- The player can close whenever he wants (GameLeap, 2024).
- Once the shop has been opened, the clock runs on even if the door is closed again; ending the day while somebody is still shopping or queueing loses that sale (player's guide).
- **Why it works:** the frozen morning. Players who love order can prepare for an hour without punishment; players who love rush open at once. The same rule is also the trap: because nothing pushes, the late game turns into waiting for restockers (09-12).

## 4. Ordering goods

1. Sit down at the computer, open Market (`020-market-app-start.jpg`). Each card shows picture, brand, price of one piece, pieces per box, own stock. Click the amount, "Add To Cart", "Purchase".
2. Boxes fall onto the pavement in front of the shop **in the same second** (`003-first-delivery-on-pavement.jpg`). A white dashed frame marks the place; big orders grow to a wall (`086-delivery-zone-full.jpg`, `084-wall-of-boxes-idle-helpers.jpg`).
3. **Delivery fee** by number of boxes: 1 to 3 cost 2 $, 4 to 6 cost 4 $, 7 and more 8 $ (gameplay.tips, March 2024; a player's Steam guide gives the same fees for orders of up to 50; the 4 $ for four boxes also in `033-tablet-order-late.jpg`). While an order held ten boxes at most, threes and sixes were cheapest: 0.67 $ a box. With today's limit of 50 (point 4) a large order is far cheaper: from 13 boxes on it beats threes and sixes, and 50 boxes for 8 $ cost 0.16 $ each (own calculation).
4. **Cart limit:** 10 boxes in the first months, 50 since 2024-10-04 (News). Before that, players sent five orders in a row.
5. Since 2024-10-04 also by **tablet**: aim at a shelf label, click, done (`033-tablet-order-late.jpg`). Needs three licences.
6. **Cheaper sources in town** (since 2025-04-03): five shops sell the same goods for about half the price, but you must fetch them yourself (N636, P431; section 12). By all we found they are open from the first day: a player's product guide of April 2026 recommends fetching everything there by hand on the very first day, "as you will be able to buy twice as much" (Steam guide 3671962454). One player writes "until you unlock the discount shops" (P431), but no patch note names a condition.
7. **Bulk offers** (since 2025-03-13): now and then a window offers a large amount at a discount, or wants to buy a large amount from you at a small margin for quick cash. The offer window runs on a timer (News, 2025-10-10). A player's guide finds that the selling offers still pay well above market price; another player calls the offers almost always a bad deal (N170). Can be switched off since 2026-08-20.

**What the player decides:** cheap and slow or comfortable and dear; many of one or one of many; buy goods or save for the next room.

Goods never spoil. There is no best-before date, no season, no shortage. A frozen fish may lie in a warm store room for a year without harm (N684, P388).

## 5. Boxes, shelves and hands

- **One box at a time.** The player carries it in front of his chest, open or closed. Running is possible. There is no trolley; this was a wish of the first two weeks and is still open after 34 months (N22, N27, N1004, N1086). Vehicles carry several boxes, but only on the street.
- **Filling:** aim at a shelf place, hold the button. Piece after piece flies from the box into tidy rows, faces to the front (`005-place-sugar-from-box.jpg`). The game does the lining-up; the player only chooses the place. This is the heart of the calm feeling (08-6).
- **One shelf place = one kind of goods.** A place holds a fixed number: from 2 packs of toilet paper to 32 steaks (own count from the Steam guide 3671962454). The whole list is in `02-content.md`.
- **Four kinds of holders:** shelf, fridge, freezer, and stall for fruit and vegetables. The goods decide where they may go (News 2023-11-10). Paid packs add bakery shelf, clothes rail, peg board.
- **Labels:** when the first piece is placed, a yellow label with picture, number and price appears. It stays when the place is empty and tells the helper what belongs there; a click removes it.
- **Empty boxes** go into the bin on the street; helpers throw them away too. Half-empty boxes can be kept; helpers merge them since 2024-11-04.
- **Product locator** (since 2026-06-04): picking up a box lights up the places that already hold that item: the shelf labels while the box is open, the storage labels while it is closed (News; P810).
- **The crate** (since 2024-12-21): a basket in the tool wheel that takes different goods at once, so shelves can be rearranged without the right box. Since 2026-05-20 single goods can be chosen in it.
- **Boxes are physical things:** they stack, fall, can be thrown far, can be walked on. Players build stairs, walls and mountains (`088-mountain-of-boxes.jpg`).
- **Storage** (from 800 $): boxes stand on the floor or in racks; the rack also carries labels (`046-storage-racks-with-labels.jpg`). A small rack place takes one kind; bulky boxes need two or three places (gameplay.tips).

## 6. Prices

1. Point at the label or open the pricing app. The window shows **average cost, market price, own price, profit** (`007-price-window.jpg`).
2. The **market price** moves a little from day to day; green or red arrows show the change (`031-pricing-app-late.jpg`).
3. Customers compare with the market price. If a thing is too dear for one of them, he leaves it and says so: "Banana is too expensive for me" (`063-janitor-mopping.jpg`).

| Price | What happens |
|---|---|
| under market | goods run out faster, more carrying, less profit |
| at market or a little over (tips: 17 cents to 1 or 2 $, or 5 to 15 %) | nearly everybody buys (gamerblurb, A-to-J, P111, N338, a player's guide) |
| clearly over market | fewer buyers per product, more anger lines, points lost; a customer who gives up on a dear item has used up one entry of his list (player's guide) |
| exactly a round sum | change is easier to count (GameRant tip, copied by many) |
| marked down (since 2025-05-01) | label turns green, more customers come (News); even 1 % off sends clearly more buyers to that item, but 1 % off everything changes nothing (player's guide) |

- **How much demand differs between goods: sources differ.** One player finds bleach bought as often as milk, three pieces at a time (N242), so that there would be no daily and no rare goods. A player's guide finds that essentials and bulky goods (toilet paper, potatoes, chicken) sell faster and candy or cake mix more slowly. Pricing slightly higher also means carrying less (P490).
- **Holes in the rule:** price 99 $ with a discount to 9.90: online orders pay the full 99 (P460); price times 100 with 99 % discount brings a lot of money from online orders (N730). P460 passes the trick on as a tip; N730 finds that even so the shop level rises very slowly and refilling becomes the bottleneck.
- **Problem:** setting 186 prices one by one, often daily, was a chore for two years. Steps by per cent for all goods at once came only on 2026-08-20 (09-13).

## 7. Customers

**What a customer does:** walks along the street, enters, goes to a shelf, looks, kneels or reaches (`068-shoppers-kneel-and-reach.jpg`), takes one or several pieces (N242: mostly three of the same), goes on to the next product on his list, queues at the shortest open till (since 2024-09-06), puts everything on the counter, pays cash or by card, takes the paper bag and leaves.

| Situation | Reaction | Cost for the player |
|---|---|---|
| all found, right price, right change | goes away content | +5 store points, the money |
| product missing | says what is missing, buys the rest. One player saw no such complaints any more in June 2026 (P810); patch 1.7.4 repaired the display of this line (News, 2026-12-22) | -1 point |
| everything too dear | complains, leaves empty | -1 point |
| too little change | angry line | -1 point |
| queue long or till closed | waits and does not leave. On the rest sources differ: no anger, only wandering (N787); complaints, but no points lost (player's guide); long waits cost points (The Guide Hall); waits for ever (P703) | the day drags on |
| fruit but no scale | stands at the scale place and calls "There's no scale here!"; never pays (N565, P402) | goods lost |
| dirty floor | points drain, according to a player's guide only when the dirt meter is nearly full | since 2024-12-21 |

Points: P111 (June 2024); proved by the result page in `010-day-one-result-page.jpg`: 23 customers, 22 content, 1 "not found" = +114 = 23 x 5 - 1.

- **The number of points does not depend on the basket**: one bun or twenty things, always 5 (N573). So growth in goods does not speed up growth in level.
- **Number of customers** rises with shop level (since 2024-03-29) and then stops: 23 on day one, about 105 to 130 a day at the top in recent builds (N338, P810, P816); one player saw it stop at 90 to 100 (N630, August 2025). In a build of spring 2024 one player counted about 40 at level 26 and 51 to 53 at level 100 (seen in an edited save), and 125 after a later update (P86). A player who tested it says the size of the shop counts most (player's guide).
- **They ask only for goods whose licence you own** (since 2024-02-24). From the moment a licence is bought they do ask, so a licence bought without money for the goods creates complaints (The Guide Hall).
- **Nobody knows you.** No names, no regulars, no memory of a bad day. "I'm never coming back" is said, but means nothing (GameSpew). In our judgement this is the greatest gap of the game (09-11).

## 8. The till

The till is a small game of its own, and those who praise it say they love being the cashier (08-10: about 25 of 998 positive reviews, point 10 of the 14 in 08, behind for example growth of the shop, own layout and playing together).

1. Step behind the counter; the view locks (`013-checkout-whole-working-place.jpg`).
2. Goods tumble onto the counter in a heap. Click each one: it flies over the scanner into the bag, *beep*, the sum rises (`012-scanning-goods.jpg`).
3. **Card:** the hand holds out a card; click; type the exact total into the terminal, confirm with the green key (`014-card-terminal-total.jpg`).
4. **Cash:** the hand holds out notes; click; the drawer opens with 1, 5, 10, 20, 50 dollar notes and 1, 5, 10, 25, 50 cent coins. The screen shows received, total, change, and what you have picked so far, red until it fits (`015-till-drawer-day.jpg`, `016-till-drawer-night.jpg`). Confirm.
5. Next.

- **Taking back a wrong note:** the notes already picked lie on the counter (`016-till-drawer-night.jpg`). At first they could not be taken back; a German review, revised in January 2025, says that now one can (P156, translated). It puts this as shouting "I want my money back", which may be its joke: whether the game has such a shout, and which key or click takes money back, was not found (see 12).
- Giving too little costs a point and is counted on the result page ("too little change").
- No countdown is shown and no combo is counted. The rush comes only from the queue you can see.
- **Jokes built in by the rules:** a customer pays 5 $ with a 100 $ note and gets 95 $ in single cents (P707); the coins pile up to the ceiling (`017-tower-of-coins.jpg`). The game allows it and says nothing. GameSpew describes it and a few players retell it (P288, P301, P707); jokes about the unpaid job or the bat are far more common.
- **Self-checkouts** (since 2024-08-20): customers scan alone (`019-self-checkout-customer.jpg`). About one in ten gets stuck (P356), a yellow triangle appears and somebody must help (since 2024-10-04). They pay back in about ten days (gamerblurb).

## 9. Helpers

Eight kinds, two of them only with paid packs; the numbers, wages and conditions are in `02-content.md`.

| Helper | Does | Does not do |
|---|---|---|
| Cashier | scans at one till, takes cards and cash; if its till is packed up, the cashier walks to another open one (since 2024-03-29) | no refilling, no other job |
| Restocker | brings boxes from pavement to storage, from storage to shelf, merges, throws empties away, opens vehicle boots to get boxes (since 2026-04-21); switches in `029-restocker-switches.jpg`; refills a shelf place only when it has sunk to about three quarters or less (player's guide) | orders nothing, sets no price |
| Customer helper | frees stuck self-checkouts, weighs fruit | no till |
| Cleaner | mops, picks up rubbish, windows | |
| Guard | stands at the entrance, chases thieves whom camera or antenna has found | sees nothing without them |
| Baker, ice cream helper | only with the paid packs | |
| Courier (since 2026-10-27) | takes the online orders the player has packed to the customers; at most two at higher levels | does not pack |

- **Hiring:** choose a card in the computer, pay a one-time sum, then a wage every day. Conditions: shop level; for cashiers also a number of finished checkouts (200 to 2,700; since 2024-10-04 sales by cashiers and self-checkouts count too); for restockers a number of racks; for customer helpers a patch note of 25 December 2024 speaks of a count of self-checkout sales as the condition, while a player's guide posted in January 2025 and updated later says one can be hired before the first cashier or restocker (today's condition not confirmed).
- **Work orders:** since 2026-09-28 the customer helper and the cleaner (janitor) each have switches for what they may do (News).
- **Boost:** until patch 1.7.0, a click on a helper cost 3 $ and made him faster for 30 seconds, up to six boosts at once (P431; `069-cashiers-with-boost.jpg`). Since 2026-09-28 the boost is chosen once in the hiring page and stays until it is changed; it has a fixed daily price, and only the time really worked faster is paid (News).
- **Levels since 2026-09-28:** each helper earns experience, gets quicker and dearer; can be renamed.
- **How it feels:** the first cashier is a great relief: suddenly there are hands free. Then the disappointment: helpers are slow, block each other, stand still in front of a shelf, wait outside in a row (`041-four-idle-workers-outside.jpg`). About 120 of 1,098 negative reviews are about that (own count, 09-4).
- **The turn of the game:** with a full team the owner has nothing to do but order and wait. One player found doing the till "much more fun" than letting the staff run everything automatically (P904, translated; also P998).

## 10. Building and decorating

- **Furniture** is bought in the Market app, arrives as a box, is carried in and opened: a **green transparent copy** shows where it will stand (red: not possible); the mouse wheel turns it (`035-build-mode-green-ghost.jpg`).
- Free placing on any spot, any angle. Snapping to a grid came on 2026-07-20.
- **Everything can be moved at any time**, even with goods on it, even while customers walk around; they find a new way or, too often, get stuck. A minimum aisle is not checked.
- **Sell** at half price (P762).
- **Light switches** of shop and storage can be moved and put on any wall (since 2025-11-14; News).
- **Paint** walls and floors by hand: buy a bucket, click each piece of wall; one bucket does 8 pieces (player's guide). Colours cost, but give nothing back in numbers (gamerblurb: "cosmetics no return").
- **Signs, front, door place, name, lights, loudspeakers** see `04-art-and-look.md` and `06-sound-and-music.md`.
- **Growth:** the shop grows by blocks of 4 x 4 metres, bought in the computer. The player is not told beforehand in which direction the next block lies (N1086).

What the layout **does**: walking distance for oneself and the helpers, room for the queue. What it **does not** do: customers buy the same at any layout, light or cleanliness of boxes on the floor (N226, Japanese player, tested). Many players believed the opposite and were happy with it.

## 11. Cleaning and thieves

**Cleaning** (since 2024-12-21): stains on the floor, bags and paper, dusty windows. Tools from the wheel: mop, sponge, bare hand for rubbish. Hold the button; a ring fills; done (`079-window-cleaning-night.jpg`). A drop sign in the corner shows how dirty the shop is; a dirty shop loses store points every so often. Three cleaners can be hired since 2025-02-11. No switch against dirt was found in the patch notes. Players who wanted calm felt robbed: "I just want to stock my store!" (N294).

**Thieves** (since 2025-01-17): look like customers, put things away and walk out. A camera at the ceiling or antennas at the door mark them: alarm and a sign over the head (`064-thief-with-warning-icon.jpg`, `071-guard-camera-antenna.jpg`). The player may run after them and hit them with a bat; they drop the goods, which can then be picked up only with the crate, not by hand (player's guide; the task box in `081-thrown-goods-shocked-customers.jpg` asks for the crate). At least one a day (P431). No reward except the goods. **Can be switched off in the settings**, which was praised from the first day.

- **More from a player's guide:** thieves walk out without a paper bag; the guard needs an antenna at the door or a camera to work, and a camera sees only where it has been turned by hand; a customer hit by mistake may stay frozen in panic and block the queue.

- The bat also works on honest customers, cashiers and friends. No fine or loss of points for it was found in guides, patch notes and reviews; the one bad effect named is the frozen customer of the bullet above. Those who are hit hold their heads and drop everything (`081-thrown-goods-shocked-customers.jpg`). About 20 of 998 positive reviews speak of the bat or of hitting somebody, many of them as a joke (own recount; for example P135, P475, P824).
- **For ours:** the wish behind it is to answer rudeness for once. Clean replacement without hitting people: a loud whistle, a wagging finger, a mop that makes the floor slippery, a water pistol for the plants, a foam box that bounces.

## 12. The town, vehicles, online orders

- **Town** (large since 2025-03-13): brick streets, traffic, passers-by, a park, a restaurant that passers-by visit (News, 2026-04-21), petrol station, five shops for goods (`058-wholesale-hall-inside.jpg`). Map with M, small map in the corner. Players find nothing else to do there.
- **Vehicles** (since 2025-04-03) are bought in the computer (Market, page "Vehicles", seen in `021-market-app-late.jpg`). One at a time (N620). A vehicle can also be sold (the game warns if goods are still in the boot; News, 2025-05-01), and a new one needs a free parking space (the game has a message for a taken space; a wrong one was repaired on 2026-03-06). The loads were changed on 2025-05-01 and, for the truck, once more on 2025-05-05 (News); older numbers no longer hold.

| Vehicle | Load | Judgement of players |
|---|---|---|
| Skateboard | 1 box | about as fast as running, roads only; but you may pick up a box without getting off (P827) |
| Bicycle | 1 box in the basket | slower than running (N569) |
| Scooter | 1 box, needs fuel, about 4,000 $ (Steam forum) | about 50 km/h against 30 on foot (N684) |
| Car (sedan) | at least 4 boxes (`078-loading-car-boot.jpg`, v1.0.2); before May 2025 only about 2 (Steam forum, N508) | in between; it "can't fit many items" (N776, January 2026) |
| Pickup | about 8 (N1086, December 2026) to 40 boxes, depending on their size: 4 large and 8 small ones, or up to 40 small ones in one trip (N508, edited after the change) | "the only good option but it's expensive" (N776) |

- **Fetching goods in town** is the best way to earn: half the buying price, so about 70 % more profit on one box of every good (03, section 6). By the guide named in section 4 it works from the first day, then on foot and with one box at a time. It is also the dullest: go there, load the boxes one by one, go back, unload them one by one (N586: "the most profitable way to play is the most boring and tedious").
- **Online orders** (since 2025-06-19): a bag sign appears; a card with name, several goods (four in the picture) and a clock of 5 to 6 minutes. Take a paper bag, collect from the **shelves** (not from storage), close, drive to the red pin, hand over (`076-online-order-handover.jpg`). Incomplete orders pay less. Two to five orders come at once (gamerblurb). The order clock stands still together with the day clock (N1000), and an order that is ignored has no consequence (player's guide). Could not be switched off for 14 months; switch since 2026-08-20; courier since 2026-10-27. This feature split the players like no other: "Sorry, you're uber eats, not a grocery store" (N604) against "driving in the wrong lane and jumping out of my car" (P780).

## 13. Fruit, vegetables and the paid extra counters

- **Fruit and vegetables** (since 2025-02-11): own stall, sold **by weight**. A scale (150 $) must stand in the shop and somebody must serve it: the player types a four-digit code and sticks the bar code on the bag (N406; "fun to put the sticker on it", P447), or a customer helper does it. Customers never weigh by themselves (P356). The game did not explain it, and a shop that sells fruit without a scale fills with waiting people who never pay (N565, P402). In the 178 negative reviews written from 3 February to 15 June 2025, 13 tell of customers who walk about and never pay, but only three of these name fruit or a scale (N421, N444, N469). That the missing scale also explains the other ten is a guess.
- **Bakery pack:** frozen goods go into an oven, a whole box at a time; after a while they are ready and move to a glass shelf; they cannot burn (Steam guide 3671962454).
- **Ice cream pack:** choose cone, one or two scoops, topping as ordered; hand over. The only counter where the player makes something with his hands.
- **Vending machines pack:** 500 $ each, stand anywhere in town but not in the shop, take 27 kinds of small goods, sell alone, must be refilled; an app shows stock and income and orders new goods (`038-vending-machine-app.jpg`).

## 14. Levels, licences, goals

- **Store points** fill a bar: customers (+5), cleaning, buying goods (+2 per piece, P756), and also hiring and new licences (player's guide). The bar empties a little for mistakes. Level 1 to 100 and a little beyond (N340: level 101).
- A level by itself gives nothing except the right to buy: licences, rooms, helpers. Between two licences lie up to 14 empty levels (42 to 56); that is where people stop (P437, N627).
- **Objectives** in the corner teach the systems in order (section 16). After them no tasks are left.
- **15 achievements** on Steam (only three until 1 May 2025; 02, section 11); the rest is self-made aims: every licence, every room, a shop in one colour, a shop that sells only bread (`051-only-bread-shop.jpg`).

## 15. Winning, losing, difficulty

- **No win.** After the last licence (level 90) the days simply go on. Level 99 opened the last of the first 23 floor sections; more sections came on 2025-11-14 (News; one player names section 31, N916). Which levels they need was not found. The achievement for all rooms asks for the last level (P466). One player on the way to the achievements: "I loved my first 20 hours of gameplay but the next 80+ hours was pure grinding for achievements" (P974).
- **Losing:** if the money is below zero at the end of the day, the shop is bankrupt. In 2024 the save was then gone (N188: a large, well-running shop deleted at 100 $ below zero; N162: a shop of nearly level 60). Since 2024-11-04 the game gives a rescue loan (2,000 $ in one player's account, P957); for some the loan was wrongly 15,000 $ with a short term and drove them round in a circle (N945, N1022; repaired 2026-09-29).
- **A shop can still be lost for good.** N917 (June 2026) took the 100,000 $ loan, went bankrupt and had to start from nothing. N1097 (24 December 2026) could not pay the bills and lost a shop of level 81. N1037 (October 2026) lost the first shop to bankruptcy, after a fault had kept all customers from paying. The button that appears after a bankruptcy leads to a new game by default (P992, 23 December 2026). So the rescue loan bridges some cases, but not a shop that has a large loan running or cannot pay its bills (guess from these reviews). The exact limit was not found.
- **No levels of difficulty**; the switches for thieves, online orders and bulk offers work as such.
- **Real curve of difficulty:** at the start every dollar counts; "For the first 1-10 hours it's GREAT! Nearly EUPHORIC." (N630); then flat and slow.
- **Mistakes that hurt beginners:** licence bought before there is money for the goods; fridge goods ordered without a fridge (P23); a hidden fee for renaming the shop pushes the balance below zero (N235); "New Game" pressed instead of "Continue" (N237).

## 16. The first 15 minutes

The table shows the start with ordered goods only. Most of its pictures and figures come from the first versions (0.1, spring 2024), when there was no other way. Since 3 April 2025 there is a second one: in the town's Deli and Grocery one box of each of the six goods costs 46.90 $ together instead of 93.80 $ (own calculation from the Steam guide 3671962454), so the 50 $ reach for all six, carried home on foot one box at a time (section 4).

| Minute | What the player sees and does |
|---|---|
| 0 | No film, no menu of characters. You stand in a bare room with wooden floor, two empty shelves, one till, a desk with a computer. 8:00 am, 50.00 $. A yellow "!" floats over the screen: "Use the computer to order goods" (translated; `001-first-screen-computer.jpg` shows it in Japanese) |
| 1 | Six goods can be bought (`002-six-start-goods-with-prices.jpg`): flour 6.32 a box, pasta 7.92, bread 11.88, sugar 13.80, oil 18.00, cereal 35.88. Fifty dollars do not reach for all when they are ordered (93.80 $): first real decision |
| 2 | Boxes drop in front of the door. The "!" is now over them (`003-first-delivery-on-pavement.jpg`). Pick up, carry in |
| 3 to 5 | Hold the button: the goods line up by themselves (cereal in `004-tutorial-stock-shelf.jpg`). The task box in the same picture asks, in Japanese, to throw the empty box into the bin outside. First little pride: a full shelf |
| 6 | "Set the price of the product": for oil: own cost 1.50, market price 4.50 (`006-tutorial-set-price.jpg`, `007-price-window.jpg`) |
| 7 | Turn the sign. The clock begins to run, people come down the street |
| 8 to 14 | "Perform checkouts 0/25". Customers put their goods on the counter: click each one, *beep*, then take notes or a card. In one press picture (`009-cash-customer-at-till.jpg`) 11 of the 25 are served at 3:14 pm, and the man at the till has only flour (4.00 $) and holds out notes. Now the player runs between till and shelf |
| 15 | 9 pm, last customer out, day ends. Result page: 23 customers, +63.56 $ profit in one press example (Famitsu). Now the balance buys twice as much. "One more day" |

**Why this start is so strong:** the player has touched every part of the business once, with his own hands, within a quarter of an hour; nothing was explained in more than one sentence; the shop looks a little better than before; and the next step is affordable.

## 17. Playing together

Since 2025-10-08 up to four players (Steam, 2026-12-25); not between Steam and other stores (News). One hosts and owns the save; the others join by room code, since 2026-12-22 also by Steam invitation.

- Everybody can do everything: no fixed roles, common purse. Friends share out the work by talking: one till, one filling, one driving (`074-coop-sharing-work.jpg`).
- Each player is seen as a ready-made figure; the four in `073-four-friends-before-shop.jpg` are two men and two women. Players cannot choose or dress theirs, as far as we found: four reviews from October 2025 to February 2026 ask for it (P580, N715, P628, N793), and no patch note since names a choice.
- Fun comes from throwing boxes across the street and from the shared rush (P817, 08-8).
- Faults: a guest holding a box can no longer click anything, in one case every 20 to 30 minutes (N1052); no return after a break-off, goods in different places for host and guest (09-6).
- No split screen (Complete Xbox). No scaling of difficulty with the number of players was found in the notes.

## 18. What makes players tense, laugh, content

| Feeling | Example from the game | Mechanism |
|---|---|---|
| **Tension** | "There's nothing quite like scrambling around your store in the early days" (P206): queue at the till, empty shelves, one pair of hands | visible queue + own hands needed at two places |
| **Laughter** | change for 100 $ in cents; an old lady with four sacks of potatoes (P65); somebody staring motionless (`066-staring-cashier.jpg`); hitting a customer who complains | the rules allow nonsense and nobody comments on it |
| **Contentment** | a freshly filled wall of shelves before opening (`053-glass-counters-freezer-row.jpg`) | order out of chaos in a few minutes |
| **Pride** | first own cashier; looking back at the first room | the same place, visibly grown |
| **Curiosity** | what is in the next licence? | locked cards with names of the goods |
| **Boredom** | restockers need 13 to 15 minutes after closing, you stand there (P123, N338) | work of helpers slower than the day |
| **Anger** | shelf full of goods vanished after loading | trust in the save broken |

## 19. In short, for the designer

- The strongest pieces are **physical and small**: hold-to-fill, beep, change, throwing the empty box. Keep them in the hands of the player as long as he wants them.
- The weakest pieces are **decisions**: price, assortment and layout change little once a sensible markup is set. Give them real effects.
- Every new system of 2024 to 2026 added a **chore**, then sold the helper against it (N293, a Japanese player, calls it a "match-pump" cycle, translated: light the fire, sell the pump). Players love new goods, new rooms, new looks; they dislike new duties without a switch.
