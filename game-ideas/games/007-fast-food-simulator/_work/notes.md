# Work notes 007 Fast Food Simulator

## State of work (update often)
- [x] brief + instructions read
- [x] store.md, news.md, achievements.md, review-history.tsv, reviews/README.md read
- [ ] reviews negative 01-05
- [ ] reviews positive 01-06
- [ ] web research (press, wiki, guides, Trello roadmap, Prologue page, interviews)
- [ ] pictures
- [ ] 13 files
- [ ] check

## Facts with source
- Steam 2916430; dev+pub No Ceiling Games; Early Access 2024-12-10 21:00 UTC; US price 14.99 USD (9.74 on sale 2026-12-25) [store.md]
- 8,831 positive, 1,392 negative = 86% (all languages) 2026-12-25 [reviews README]. Recommendations field 8,976.
- 11 achievements, 3 hidden. 8 visible: Clean Restaurant 95.4%, First Burger 91.8%, Happy Customers 76.9%, Ice Cream Machine 63.7%, You Are Fired! 18.3%, Hoarder ($1000 at once in Market) 11.9%, Business Growing ($5000 in wallet) 10.7%, Famous & Fabulous (popularity at peak) 10.5%
- 22 languages. Co-op up to 6. voice + text chat. Windows only.
- Prologue: Steam 3099020, released 2024-10-07; page 2024-07-18; trailer 2024-08-27
- Engine Unreal 5.3 -> 5.5 -> 5.8 (0.6.0). EOS from 0.6.0.
- Updates: 0.2.0 (2024-12-14 difficulty re-scale: Easy, Normal new, Hard(=old Normal), Very Hard(=old Hard), Nightmare(=old Very Hard)); 0.3.0 (2025-02-21 AI Restocker, BIB rack soda refill, pause SP, personal banlist, Market UI rework, day limit 15); 0.3.1 (02-27); 0.4.0 (2025-04-30 AI cashier (rework?), Renovation App, 3 sets, patty flip, ready-to-serve screen, multi-hold ingredients, office clock in kitchen, chicken patties individually, Computer UI rework w/ buyable backgrounds); 0.4.1 (05-09); 0.5.0 (2025-06-05 order monitor filters, monitor near fries warmer, trash system, trash bags in market); 0.5.1 (2025-09-23), 0.5.2 (2025-10-09); 0.6.0 (2026-11-21 mini open world, online orders, delivery driver, full controller, female locomotion anims, Management tab to switch off order types; UE5.8, EOS, Common UI); 0.6.1 (11-23 unstuck motorcycle, classic map); 0.6.2 (11-26 online burgers labelled); 0.7.0 (2026-12-17 Cook up to 2: beef patties, fries, nuggets, chicken patties; snow map; Christmas theme, santa hat; Burger Maker in works)
- Launch (0.1?) content 2024-12-10: Drive-Thru, co-op 6, new AI employees, Coffee machine, character customization, receipts, player collision off, new difficulty modes, sprint, customer feedback, burger labeling, cheese/onions/nugget/nugget box/chicken patty/mustard/coffee/milk/coffee cup/drive-thru bag in market, colour blindness, customers use the restroom, adjustable day length, interaction permission, customer reaction sounds, restaurant name text styles, manager's office
- Mood: 93-95% through Mar 2025; falls to 87% by May-Aug 2025; 44% Sep 2026 (low, long silence from Oct 2025 to Oct 2026); recovers 87% in Dec 2026 after 0.6.0/0.7.0. Negative: "abandoned", AI art.

## Review reading log
(see below, one block per portion)

### negative-01 (N1-N194, 194 reviews; Dec 2024 - Feb 2025) READ
Points (rough counts of reviews that raise it):
- Abandoned / no updates / no communication (many are EDITED later): ~55. "last updated in october", "No updates in 7 months", "abandonware ai slop, so many undelivered promises" (N1)
- Solo unplayable from about level 15-20, needs cook/cashier/drive-thru AI: ~40. N41 "ingérable à partir du niveau 15 en solo"; N111 (182 helpful) "you are literally the only one behind the counter"; N87 "Basically impossible to play solo after you get a few menu items"; N120 drive-thru; N175 "impossible to get pass level 15-20 solo".
- Too little content / repetitive / boring after few hours: ~35. "just the same thing every day" (N131)
- Progress slow/meaningless: unlocks only ingredients, no restaurant building, restaurant starts fully furnished, money irrelevant after ~level 30: ~22. N111, N113 "every unlock as you level actively makes the game harder"; N98 "you dont unlock CHEESE for like 20 arduous stressful level ups"; N73: ketchup level 3, fries level 15, cheese 25 (early numbers); N103 fries and drive-thru unlocked same day.
- AI art (key art/logo): ~11, but very helpful votes (N59 87, N88 84, N155 107, N84 45, N134 31, N61 20)
- Price too high ($15): ~18; "This is a $2.50 game" (N38)
- Motion sickness even with motion sickness mode/FOV 110: ~10 (N20, N65, N79, N85, N90, N94, N99, N147, N187)
- Stock vanishing overnight (food in fridge, ketchup): ~8 (N48, N57, N67, N91, N121, N170); opened ketchup disappears overnight unless stored
- Crash/lag/performance/multiplayer disconnects/kicks: ~14 (N35, N55, N69 10 disconnects in 2 h, N81, N110, N112, N119, N143, N182)
- Trolls in public lobbies (burn all patties, hidden tools), being kicked: ~5 (N92, N108, N109 Japanese players kick silently, N175)
- Unrealistic custom burgers "3 squirts of mayo, 2 squirts of ketchup, 4 pickles..." no set menu: ~6 (N53, N62, N138, N120)
- Carry only one item at a time: ~5 (N75, N140)
- UI: computer screen doesn't fit (N118); coffee double shot unclear, no tutorial by the coffee machine (N76)
- Burger can't be reopened once wrapped (N168)
- Asset reuse, asset flip: ~3
- N80 etc.: receipt has collision, blocks shelf (N28)
Quotes: N161 "The game itself is a husk." N47 "McDonalds is rough, but I'm lovin' it. Too bad it got closed down and abandoned." N159 "Can't pull the fire alarm." N163 "It's stressfull as hell!!!" N146 smart unlocks after refund window
Facts: 1 day lasts 8 min at some setting (N169), 12 customers/day at day 15 with 2 players; "10 Gäste" (N42); server=tray carrier + busser hired at restaurant level 5 (N28); store has easy mode; popularity stat raises number of customers.
Details from full texts in portion neg-01:
- N142 (9.1 h): "Actual rushes during peak hours instead of a constant flow of customers"; hired help INCREDIBLY slow; only one of each AI type (Jan 2025); only bussers + food delivery; screens show 3-4 orders at once, must click and scroll or minimise; no "bump"; can prep up to 60 patties in morning and leave out all day; wants timers in cooking stations, variable customers.
- N75: customers order at counter, pay at table; 10 customers = $17 profit; customers never clean trays; game largely uses one asset pack from Fab: https://www.fab.com/listings/73e1db26-54d7-43b0-b7a7-a61a6e8771fb (check!)
- N82: difficulty level at first only changes customer frequency; frozen burgers in freezer kept; cooked burgers left at end of day disappear even in fridge; can't carry more than one tray
- N164 (group of 3, 03/2026 edit negative): wants lunch rush/dinner rush, meat timers, custom menu (#1, #2), own prices, explanation of difficulty on start screen
- N165: "toujours les mêmes tâches, aucun évènement spécial"; wants influencer event
- N103: servers stand idle; tray "levitates in front of them"; hair like helmets
- N33: customers' AI voices "screeching when you bring them their order"
- N73: coffee machine button makes a screech; players use it to annoy each other

### negative-02 (N195-N398, 204 reviews; Feb - Jul 2025) READ
- Abandoned/slow updates/small updates: ~55 ("The devs have in fact not started cooking" N302; "feels more like a long demo" N262; 0.4.0 "change color of the restaurant" N315; N320 half year two updates, no new dishes)
- Solo impossible from level 15 / drive-thru: ~40 (N195 14 helpful; N322 148 helpful "once drive-thru is unlocked at level 15, you CANNOT solo this game at all"; N374 cashier NPC only takes orders, does nothing else, not the drive thru; N375 33 helpful "everything requires a dedicated click")
- AI art: ~12 but highest helpful counts: N203 269, N242 135, N217 115, N228 79, N369 75, N251 39, N226 33, N204 22, N286
- Motion sickness: ~22 (N197, N210, N215, N227, N235 "whole group got sick", N236, N240, N244, N245, N259, N276, N285, N288, N291, N300, N340, N344, N347, N370) -> strong and universal: chinese, korean, taiwanese, russian, turkish players
- Boring/repetitive/content: ~35 (N230 "just a streamer game"; N209 "Bones and no meat"; N384)
- Price: ~20
- Menu control missing: N398 (172 helpful) "as soon as you unlock something, customers can order it whether or not you've stocked the item" -> want to choose menu
- Food vanishes overnight if fridge door left open or not in right storage: N324, N325 (32 glasses of milk "stolen"), N387
- Burger can't be unwrapped: N213, N254, N324, N368
- AI bugs: cashier stands with tray in a corner, disappears, stuck (N337, N362, N364, N367, N372, N386, N389); restocker stands all day and still paid (N372); busser stuck (N352)
- Crash at load / integrated graphics no longer supported after update (N314, N396, N334, N338, N345, N346, N350, N366); progress not saved (N252, N292 no mid-day save; N391)
- Trolls + kicks in public lobbies (N220 "they kick you within 3 seconds", N358, N393 "Most toxic community", N270 discord)
- Realism: burger order of build wrong (N214 ex Whataburger team leader: top bun first...), customers pay at table/collect money from tables (N295), tray handling (N244)
- No music though there is a music slider (N390), no music (N311)
- Everything ready made, no building (N293, N271 stuck in the restaurant), fixed: "couldn't choose name"? (N321)
- Asset flip look (N304, N388)
- Voices "really loud/robotic voices" (N369)
Quotes: N325 "left the fridge door open and my 32 glasses of milk were stolen from me overnight"; N361 "i wish i didnt work in fast food so i could enjoy this game."; N351 "Its like working at mcdonalds but instead of being paid u have to buy and pay for this game."; N319 "Stressed me out that much i had to stand outside the restaurant"
Alternatives named: Overcooked, PlateUp!, Supermarket Together (free), Supermarket Simulator, Burger Shift: Team Rush (3804930), Lethal Company price
Details from full texts in portion neg-02:
- N233 (32.7 h, updated for 0.3.0/0.4.0/0.5.0): nightmare in group = "chaotic but fun"; only 2 sets of sauce holders and ingredient holders assumed; ONE drink dispenser + ONE coffee machine: drink ~15 s to fill with ice, coffee "a solid minute if it has double milk"; AI cashier of 0.4.0 only accepts orders ("very useless for the price"); 0.4.0: no way to tick an order "ready", close on every screen; 0.5.0: filter saving does not work, can't rename filters, market sorted by category not by unlock level; trash = just another chore+product; content done in 10-12 h with friends
- N322 (148 helpful): easy mode = customers don't get impatient; can switch off drive-thru in restaurant tab on computer; wants 15-patty flip, timers on fryers, soda low warnings, venues, upgradeable equipment; "4-7 hours of play"
- N337: each box of beef patties gets its own shelf in walk-in; restocker puts boxes "willy nilly" on shelves; AI cashier breaks mid shift, needs restart of day; closing early = lost profit + popularity
- N390: NPC doubled at table; no background music though slider exists; no reopening wrapped burgers
- N384: cashier only puts the order ticket on the tray
- N367 (Turkish): no on/off or heat setting on grill; no bills for electricity/water/gas; no dish/tray washing; no washing vegetables; more sauces wanted
- N196: wants item unlocks live not at end of day; closing doesn't kick out seated customers; auto-disable new items until you stock them
- N202: first levels only plain burgers; "progresión tan lenta"
- N360: "sort of both boring and overwhelming"; controls easier than Cooking Simulator but lacks its substance
- N309 (ru): no silliness, only routine, "not even funny hats"
- N331/N339/N395: dev team said to ban critics on discord/forums

### negative-03 (N399-N632, 234 reviews; Jul 2025 - Feb 2026) READ
- Abandoned/no updates/silence: ~85 (biggest theme of this period: only 0.5.1/0.5.2 small patches in Sep/Oct 2025; then nothing) N451 (130 helpful) "Dead game. Devs updated nothing since release worth value"; N604 (174 helpful); N609 "Adding an update of 'what's coming' ... just to not get the label by Steam"; N610 "Yall making an open world before the fast food portion of your fast-food game is even complete"
- Solo impossible from level 15 (drive-thru + fries): ~38 (N418, N421 "please add option to turn features off", N443, N544 "stressed me like im playing Dark Souls!", N548)
- Staff do trivial jobs; cashier does not make drinks, does not take drive-thru (N480, N554, N571, N630 13 helpful)
- AI worker bugs (cashier stuck on wall, frozen with tray, dance, vanish, still paid; servers don't serve): ~17 (N408, N414, N427, N428, N429, N435, N480, N488, N491, N503, N517)
- Repetitive, boring, content finished in 5-10 h: ~40 (N585 18 helpful; N596 "after level 18 rinse & repeat")
- AI art: ~15 (N514 182 helpful, N570 330 helpful (highest), N431, N441, N442, N463, N522, N523, N530, N535, N553, N585)
- Motion sickness: ~13 (N437, N447, N483, N504, N513, N524, N575 3 of 4 friends, N616, N623, N624)
- Price: ~18
- Money pointless (N426, N608 "desde la primera semana, jamas volvimos a bajar de los $1000")
- Prepped/cooked patties vanish overnight (N473 16 helpful, N477 13 helpful, N486)
- Crash/won't load/freeze: ~20; Steam Deck not working because of Epic matchmaking (N474, N489); EOS change criticised (N464 35 helpful)
- Bans/bad moderation on Discord: N413, N519, N604, N563
- Tedious chores: draining oil every day takes forever, no upgrade (N529 18 helpful); unloading delivery one box at a time (N480: 3 minutes for >1000 $ of goods); prep takes longer than service
- Order screens too high, must look up; no check marks for what's done (N480, N630)
- No music (N461 "No in-game music is a bold choice.")
- Women have no manager's outfit (N419)
- Labels: root beer/"beery"? drink names too small to tell apart (N606)
- "buns are in the wrong order" complaint confuses new players (N499)
- "every burger must be unique" unrealistic (N436, N569, N591)
- N536/N534 multiplayer join fails
- Community: lobbies kick at once (N445, N508)
Alternatives: medieval tavern simulator (Tavern Manager Simulator), Supermarket Together
Quotes: N514 "Game is a lot of fun but the devs should consider hiring a real artist now to update their thumbnails."; N600 "The game is interesting but is a mile long but an inch deep"; N494 "Would be perfect if there was a cook role"; N433 "you can go work at a mcdonalds AND get paid REAL MONEY"
Details from full texts in portion neg-03:
- N404 (3 h): prices "random" - a plain hamburger and a full double both paid about the same?; day max 15 min real time; "everything is just magically cleaned for the next day"; wants customer variety (police, firemen, construction), stray animals; screen tearing; talk to customers
- N481 (5.3 h, German): level 15 after ~6 h; 1/3 of the content levels after 3.5 h; order number stands in corner of tray and is covered by food; kitchen too small, players block each other; easy = no patience bar; 1-2 min waiting between customers on easy; can't order more than 4 of one item at once (market limit); boxes can be put down beside the truck door but not on the kitchen floor; invisible wall at the counter front; loose ingredients vanish overnight unless shelved; "Totenstille" - no music; bun wrong way up in anim
- N492 (9 h): staff only from level 5; host only can hire/fire, so achievements (You Are Fired!) impossible as a guest; no ambience, "die Welt ist tot"; no games machines/decor; not reopening burger; needs 2 employees where one waiter would do
- N441: milk must be kept hot, but patties stay fine all day; refill syrups, never ice cream machine; trash can on shop floor is infinite; they play with drive-thru off
- N571: three employees, each ONE job; busser leaves trays by the bin
- N546 (19.6 h; re-written about Dec 2026): 0.6-0.7 features "Sammlung von Ideen", cook staff drop spatula and burn patties, delivery drivers don't return after first delivery (community reports); planned EA was "six months to a year"
- N550: 90-150 $ profit per day at level 15 solo, max 11-12 customers (easy)
- N591 (ex McDonald's): customers leave payment on the table; buns aren't toasted
- N519: dev banned critics on forum; "26 May 2026 abandoned"
- N606: "root beer" letters too small
- N628: kitchen not enough space for more than 3 people; "You start with a blueprint restaurant"

### negative-04 (N633-N835, 203 reviews; Feb - Jun 2026) READ
- ABANDONED / no updates / no communication / bans on Discord: ~150 of 203 (dominates; N740 212 helpful; N689 174; N806 136; N752 109; N640 79; N664 65; N763 51)
- Also: solo after lvl 15: ~18 (N647, N683, N717 (jp: potatoes added -> can't keep up), N737, N799, N834)
- Repetitive/finished in 5-10 h: ~30 (N680 all seen in 10 h; N715 "Once you get to lvl 25 its all the same"; N770 lvl 25; N757 3 h; N747 5 h co-op)
- Employees "useless and just stand there 90% of the time" (N765); one glitched "rubbed her butt on a chair" (N722)
- Join-in-progress bug: guests joining after opening see order screens black (N759, fixed in 0.6.2)
- Food vanishing: N645, N700
- Motion sickness/glare: N636
- AI art: N644, N673, N686, N689, N776, N777, N810, N812
- N654 (14 helpful, Chinese, excellent design critique): (a) management almost zero, money only restocks; menu not customisable; popularity system crude; (b) staff do the simplest jobs only; (c) levelling up is FEARED because it means more work without more hands: negative feedback stronger than positive; (d) high realism not turned into fun - should let players create own menu/recipes; (e) clumsy fiddly controls: making a cola means aim at cup, slowly move to small holder, small button, ice machine, button, find free spot on tray - "precision like an FPS without the reward"
- N682: multiplayer >2 people is dull for the first ~3 hours because only plain burgers: two people have jobs
- N736 "The entire restaurant is a $50 asset pack from Fab.com"
- N702 claims devs formerly "Clock Wizard Games" (unverified! player claim)
- N791: grilling percent system, above ~105 % customers refuse
- N652/N492: guests can't get some achievements
- N643 strangers can sell your supplies, mess food prep
- N772: customers' super reactions to getting their food "quite hilarious"
- N699 (tr): burgers cooked in the morning never cold
Quotes: N689 "development is at a pace that makes project zomboid look like it's riding in a lambo"; N693 "devs announced an open world nobody asked for and went radio silent"; N801 "Abandoned like the cold, stale bread left on the counter"
Details from full texts in portion neg-04:
- N791 (8.9 h): grilling percentage; beyond ~105 % customers refuse; customers complain about build order of burger; don't pay upfront; don't throw away own trash; wants "serving" instead of counts
- N800 (86 h): on easy you can finish after hours; "If you play normal as a single player you're screwed level 30 and over"; prep takes as long as the day
- N715: dev said Team of 4 people
- N722: a customer on the toilet farts; "pre shift huddle" wish (repeat of N74 blurred toilet + farts "rigolos")
- N805: no music -> players run Spotify
- N726: played by controller mostly (before 0.6); could not write order number on the burger with controller
- N767 build list: 0.1 (2024-12-10), 0.2.0 14 Dec 2024, 0.3.0 21 Feb 2025, 0.3.1 27 Feb, 0.4.0 30 Apr, 0.4.1 9 May, 0.5.0 5 Jun, 0.5.1 23 Sep, 0.5.2 9 Oct 2025; Steam adds a public note after 12 months without update event
- N662/N664: discord cycle "Any updates?" - players "feeling gaslit"

### negative-05 (N836-N1032, 197 reviews; Jun - Dec 2026) READ
=> ALL 1,032 negative texts read (5 portions).
- Abandoned/no updates: ~150 (N961 199 helpful, N844 83, N864 94, N939 70, N895 56, N1014 46, N990 41, N896 35, N985 25)
- After update 0.6.0 (21 Nov 2026) still negative: "mid at best" (N1027), "only added online orders. No new food items, no new NPC" (N1015), N1014 "took 1 year for an update"
- Solo problem: ~20 (N855, N919 "level 15 (an 8 hour endeavor...)", N940, N1003 "alleine total demoralisierend")
- Controls: N845 (kr) click/right-click/E split with no logic; N957 controls + difficulty
- Community speculation that the devs re-released it as "Burger Shift: Team Rush" (N856, N923, N796) -> check
- Forced buying of unlocked items (N899)
- Bugs at join (N967), waiter doesn't take orders (N960), trays not cleanable (N986, N999 day 1), patties vanish (N929, N1012)
- Motion sickness N893
- Crash N928, N935, N1010, N1017, N1019, N1023
- Website lists 5 people (N864 "if you go on their website its only 5 people working on it")
- Trello + Discord links in N895
- PS5 version promised? (N966) (unverified)
Quotes: N844 "Game is fun to a point, but the lack of end-game and promised updates hurts."; N906 "Other sims feel way more chill and calming, this isnt"; N937 "My son has never had a job before and I can tell you ... very much like working at minimum wage with other schmucks."
Details from full texts in portion neg-05:
- N855 (7.9 h solo, level 16 "out of 30"): 15 customers in one game day of 10 real minutes; order example "double burger with 2 pieces of lettuce, 3 tomatoes, 4 pickles, 2 onions, 3 squirts of ketchup, 2 squirts of mayo, diet drink with exactly two ice cubes and a vanilla ice cream"; drink gets warm, fries cold, ice cream melts into soup; patience: 2.5 min until order taken, 3.5 min for food once accepted; drive-thru opened at ~15 without notification -> missed 5 orders; fired cashier because she accepted orders too quickly; only 10 % unlocked $5000 achievement
- N864 (32.7 h): past level 16-17 forced to easy; last unlock level 20-25; cap level 30; boring after 20-30 h; socials silent
- N856 (19.2 h): first tutorial steps: spawn by a (blue) car, name restaurant, turn on computer, market icon, order patties, buns, wrappers; claims Burger Shift identical (Nova Telum Studios) - PLAYER CLAIM, check
- N927: coffee: one press fills 36-100 %, customers want exact beans count
- N1031 (Dec 2026, after 0.6/0.7): online orders cancelled if slow, food thrown out; no visible indication of new online order; veg must be stored in fridge or despawn and game doesn't tell; unwrap missing; wants "freshness" status + microwave
- N846 (kr): server puts tray on table even after customer left; complaints shown as text over the customer's head at counter, not visible from kitchen; cashier leaves old receipts on trays; employees make you angry instead of relieved
- N908: "The game is pulling your focus across too many simultaneous timers ... starts feeling like you're being managed by the restaurant."
- N852: door paint only colours one door; people look depressed
- N986/N999: guests can't clean trays; day-1 trays can't be cleaned (script bug) after 0.6 playtest
- N836 (51.9 h, ex fast food worker): "The immersion is first rate, with the only abstract interface you ever see in-world being the character customization screen when you visit your locker"

### positive-01 (P1-P96, 96 reviews, long ones; Dec 2024 - Feb 2025) READ
What they praise (count):
- Fun with friends/co-op chaos, shouting: ~40 (P6, P7, P13 345 helpful, P43 42, P52, P65)
- Feels real: people who worked in fast food recognise it: ~18 (P13 345 "got locked in the freezer by my co workers", P35, P38, P53 manager, P70, P74 169, P79 100, P85, P22)
- Time flies/addictive: ~12 (P52 "I blinked and 4 hours were gone.")
- Easy mode, no patience loss: ~8 (P59 259 helpful; P25; P42; P93; P95)
- Big step up from prologue: ~10 (P8, P25, P78 collision off)
- Good optimisation/graphics/polish: ~10 (P1, P38, P84)
- Humour: P2 (155) "Once they add people cussing you out like in real life", P45 "Our ice cream machine isnt broken" (96), P67 (322) 'lore' - customers arrive alone but eat with someone who appears when they sit
- Even positive reviews ask for: cook AI (~30), set menu/less custom orders (~10: P55 88 helpful, P15, P80), unwrap burger (P25, P69), pause (P26 113 helpful, P56), building up from a small place (P20, P63, P75), more recipes/themes (P32 324 helpful), solo tablet showing orders (P73 70 helpful), ban button for trolls (P68), background music/crowd noise (P9, P35)
Facts/tips:
- P12 (Chinese translator, 62 helpful): patties don't cool -> fry several trays before opening; use patty tray to load/unload in bulk; the outer part of the grill is hotter ("越靠近外面温度越高") -> cooks faster; patties can be put in containers in fridge if raw; lay wrapping paper and open bun in advance; put trays at counter & drinks machine in advance; "?" yellow sticky notes explain machines; sprint; collision off
- P14 (jp): Easy/day length; if fridge door left open food vanishes; unpacked cabbage in a box doesn't vanish; after 0.2.0 fewer customers+longer wait in Normal; wait time is LONGER after order accepted and seated
- P39 (jp, 2 players 9 h): fridge near fryer loses cut ingredients (bug); cheese on patty after flipping, reaches 100 % immediately but doesn't burn; server works: put receipt on tray, add items, look at tray, press E -> green check -> server carries; busser collects trays on top of bin, trays must be brought back to the counter by you; fryer oil: >80 % contaminated -> food "bad condition", can't go in the warmer; oil change with the black pot beside fryer, then to waste oil bin behind the shop; carry over list (see full text)
- P57: 75 h, on hardest with drive-thru possible with enough people; permission settings stop trolls ordering/throwing
- P60 level 70 in 62 h (level cap?), all unlocked; "a double coffee button"
- P90: past day 10 only easy; 4-8 customers a day lost otherwise; 5 orders left after 9 pm
- P53: ex restaurant manager wants staffing plan by stage
- P41: solo trick: cook at least 12 patties before opening
- P46/P4 price in Brazil about 50 R$
Goldmine P39 (jp, 9.5 h, Dec 2024) - rules:
 * Business hours 9:00-21:00 fixed; a longer day length only makes the clock run slower.
 * Collect money from table after customers leave, or you don't get paid; throw tray rubbish in bin, put tray on top of bin or under the register.
 * Orders must be served on a tray; put the receipt on the tray first.
 * Dine-in receipts = number only; drive-thru receipts start with "DR". Drive-thru: put paper bag beside drive-thru register -> stick receipt on it -> put finished items in (contents not visible from outside) -> open window -> hand bag to the customer in the car (AI does not do it).
 * Doneness 95-100 % is best.
 * Coffee, drink, ice cream too warm/cold -> complaint; make ice cream last; drinks without ice get warm faster.
 * Fries once in the fryer can't go back into the box.
 * Cheese: from cheese box to ingredient container -> patty grill one side -> flip -> place cheese on the grilled top -> plate.
 * More oil in fryer = slower contamination; at about 80 % contamination the end product reaches 100 % and shows "bad condition" -> cannot go in warmer; change oil with black pot beside the fryer, hold mouse button; 100 % oil doesn't fit in one pot; empty in waste oil bin next to the dumpster behind shop (hold ~5 s).
 * Carry over to next day if in fridge: cut & uncut ingredients, raw beef patties on tray, boxed chicken/beef, milk. On counter OK: bag of buns, coffee cups, coffee beans, wrapper STACK, soda cups, paper bags, ice cream cups, trays. Always lost: single wrapper sheets, chicken/fries in the fryer, anything cooked (even slightly).
 * Fridge near fryer had a bug (cut ingredients lost) in Dec 2024.
- P76 (ex McDonald's 2.5 y): wants grill cleaning, warm drawers, freezer temperature, hand washing, pests, conveyor belt

### positive-02 (P97-P253, 157 reviews; Feb - Jul 2025) READ
- Friends/co-op chaos, laughter, shouting: ~60 (P138 110 helpful, father/mother + 7-year-old daughter on Easy; P189; P195 (jp) max difficulty as team puzzle; P204; P240 difficulty up to nightmare)
- Realistic, fits those who worked in fast food: ~25 (P97, P137, P158 65, P169, P175, P194, P212, P228 122)
- Addictive/time flies: ~15 (P161 "OBSSESSED", P177, P209, P210, P123)
- Anticipation of the next unlock: P179 (26) "I have yet to unlock cheese... mystery of whether cheese ever becomes available that gives me hope" / P123 same
- Humour: farts (P113), customers' "UHUUU" cheers (P185, P241 "HELLO"), lock in the freezer (P138)
- Streamers brought them: Neebs Gaming (P86, P98, P100), CaseOh (P76), youtube creators (P138), Smi7y (N191), Hololive (N854)
- Good stability/graphics/optimisation: ~12 (P106, P166, P217)
- Same wishes: cook, unwrap (P238 112 helpful), customisation, music/radio (P219, P150), ding when fries/burger ready (P177, P245), cart for deliveries (P147 74 helpful), ladder for top shelf (P180)
- P143: "capped in progress at 30 levels although you can still go higher"
- P151: wants to buy licences on own choice instead of auto unlock; drive-thru opens at once
- P229: too realistic for a game
- P240: with 5 people on Normal nobody busy; Nightmare absurd - gap between difficulties too big
Details from full texts pos-02:
- P194 (7.7 h, May 2025, v0.4.0; $20 price Canada?): 4 employee types: tray deliverer, table cleaner+bill collector, cashier, truck unloader; "Each of these employees costs only $30 a day"; day starts 9 AM, clock frozen until you OPEN; at 9 PM last customer leaves, again unlimited time; best to order at end of the day (refills done); 3 condiments (ketchup, mayo, mustard) + 4 toppings (lettuce, tomato, pickles, onion) + cheese at about 25; first levels no topping; "It's so satisfying to develop your prep area so you can efficiently craft the custom burger orders"; ice melts, ice cream warms, fries cool; patties never cold even 12 h later; can turn off drive-thru; ready tray stays on the order screen until customer has it -> made same burger twice; can "hide" order by focusing on the screen; cashier spawned outside behind the store -> fire and rehire; washroom: toilet paper holder, sinks, toilets interactable but do nothing; playable till level 30
- P205: easy/normal/hard/very hard/nightmare; customers have exaggerated reactions on receiving order then eat silently
- P134: max 4 items per order
- P143: "capped at 30 levels although you can still go higher"; 3-player split: burgers / counter+drinks / floater
- P195 (3 players max difficulty): 5-7 open orders constantly; solved by storage layout, prep, visiting others' servers for inspection, roles + calling out -> pride; "low difficulty for chatting, high to train teamwork"
- P204: use a separate save for public lobbies; needs dedicated GPU
- P229: doneness bars need standing beside; real chains have beeping timers
- P166: likes NOT having to decorate

### positive-03 (P254-P441, 188 reviews; Jul - Nov 2025) READ
- Friends/co-op/shouting/laughing/team organisation: ~80 (P302, P338, P360 "All fun and games until your friend is forced to put your other friend on a performance improvement plan", P436 voice chat turns into order numbers only)
- Real job feel, respect for fast food workers: ~30 (P269, P318, P355, P385, P386 "I got hired at McDonalds after playing", P424, P425)
- Addictive, one more day: ~18 (P307, P280, P401)
- Easy mode saves solo: P283, P288, P351, P401 (8 min day, no drive-thru)
- Progress: each level brings something new: ~12 (P272, P298, P310, P317, P441) but nothing after 30: ~8 (P306, P327 level 50, P335, P352, P364, P387)
- Likes that there's no cleaning (P296 "Just please do not add cleaning the grill", P418 "glad there's no cleaning", P336)
- Players' tricks: P372 hire restocker before opening, let him carry, fire him before open -> no wage; "time stands still before opening"; P326 play Normal to level 3 then Nightmare -> lots of money; P374 day length must be set again each time (not saved)
- Complaints within positive: cashier stuck (P277, P284, P334, P340, P364, P369, P372), motion sickness (P262, P267, P330, P336, P358, P372, P406, P409), no music (P295, P392), one box at a time (P329, P336, P369, P411, P425), restocker puts everything on racks beside the truck (P425), oil gets dirty fast + expensive (P365)
- P342: raw patties and whole lettuce keep in the freezer; cooked and cut do not
- P406: anti motion sickness settings that worked: V-Sync on, quality highest, blur off, FOV 110, sit further from the screen; "motion sickness mode has no effect"
- P324 humour "profit -150$"
Quotes: P436 "conversation is reduced to order numbers and product names" (jp, paraphrase), P289 "It starts easy, ends up with performance management of your friendship group and frantic order filling."
Details from full texts pos-03:
- P320 (20.9 h): "Do not enter a bathroom stall just before a guest does. You will get a bad reputation"; new item available on the PC before the unlock is shown at end of day -> order at once; easy setting good
- P258 (8.2 h): big jump between hard and medium; prepped product must be in WALK-IN with door closed or "it all gets deleted"; if an order is messed up in a certain way the cashier breaks; wants estimate of customers per day; unwrap; staff "really cheap"; "somehow everyone looks really old" (characters)
- P302 (35 h, 4 players, French, funny): roles: 2 kitchen, 1 counter (orders, fries, ice cream, drinks, coffee, trays), 1 waiter who complains
- P372 (15.3 h): cashier bug triggers: no trays under the register; 6 trays already on the counter; new orders after 21:00; wish: competition of two restaurants with the same back office
- P392: wants list of mistakes in order; music; speaker/radio
- P429 (10.2 h, 3 players, very hard): all unlocked in 10 h; on sale about 5 dollars (Turkey?)
- P306: only a popularity gauge; wants second value "happiness"
- P317: country/language field for sessions wanted
- P405: hiss of the fryer, details -> authentic

### positive-04 (P442-P611, 170 reviews; Nov 2025 - Mar 2026) READ
- Friends co-op fun, comic arguing: ~95 (P454, P502, P559, P588 (kr) serious debate before opening about improving the process is the joke, P594, P607 "great way to find out who the 'lazy' one is")
- Real work feeling (loved ironically): ~25 (P478, P510, P514 "I just put in a 6 hour work shift while being unemployed", P547, P562)
- Addictive/time: ~20
- Solo flow state: P545 "It's weirdly meditative once you get the flow. The AI staff ... help without making it too easy."; P606 "so satisfying when you finish a day"
- Escalation "war simulator" at 15: P447
- Humour: spying on customers in toilets P450, "Some old lady pooped on the ceiling" P568, walking over burgers on the prep table to shortcut P559
- Compared: Overcooked "but more complex in the making of the food, without all the obstacles" (P507); Papa's Burgeria (P535, P236); shawarma/wrap shop sim (P460, P462); Cooking Simulator (P462)
- Player count: P605 (German, 8 helpful) alone: pure stress; 2: hardly time; 3: better; 4: child's play; 5: can raise difficulty
- P606: last product to unlock = chicken nuggets
- P597 (3 players very hard to max level): AI does what it can; burger / drive-thru+fries / drinks+ice+nuggets = just works
- P565 AI thumbnail 28 helpful; P483
- P604: drive-thru upgrade automatic; NPCs single-purpose
- P477 streamers' Twitch chat co-op; starting on Nightmare solo not intended
- P554 griefing: expensive orders then thrown in the bin
- P563 (31 helpful; 7 years in fast food): busser should return trays, cashier should do drinks, unwrap, auto label with ingredients
- P572 fridge near the PC bug, items lost
Details full texts pos-04: P445 (German 27.6 h, 4 players): drive-in is his "final boss"; "Scheitern, lachen, neu starten"; assets look generic, "Unreal kit"; P470 drive-thru used too little by NPCs vs counter, too much coffee ordered, slow evolution; P477 Nightmare solo not intended; customers "WAY too excited" when served; wrapped items can't be undone; P494 cashier only puts tickets on tray, stands there doing nothing; P523 parent with daughter: public lobbies uncomfortable, private co-op great; "Shallow mechanics", "Clunky controls"; P533 cursor size/colour for visual accessibility; P595 manager's office has no purpose, wants hand washing, use for fire extinguisher, freezer door penalty, food inspector, lunch rushes; idle staff look odd; P604 lobby staff don't check the restroom, don't return trays

### positive-05 (P612-P837, 226 reviews; Mar - Aug 2026, the silent months) READ
- Friends/co-op ~110 ("Fun with friends. Lonely and stressful when alone." P669, 24 helpful); P641 "one more round"; P711; P720; P737; P780; P781 jokes about colleagues
- Alone too much after level 13-15 / needs cook/drive-thru staff: ~45 (P616, P620, P712, P714, P715, P750, P757, P765 23 helpful, P772, P787, P790, P805, P823)
- Realism/work at McDonald's: ~20 (P645, P673, P674 refunded because too real, P740, P817 "I love coming home from my fast food job to relax and work a fast food job", P794)
- Abandoned/slow updates but still good on sale: ~35 (P613, P632, P646, P651, P680, P758, P774)
- Everything unlocked: P666 (level 23 in 4 days/8 h, limit 30), P688 (after 30 fun drops), P703 (7 h maxed), P771 (one week with friends)
- Easy mode lets you play solo: P636, P644, P658, P694
- Runs well: P739 (integrated graphics!), P782, P806, P725; runs badly: P731, P662
- P725: solo: "LEAVE THE DRIVE-THRU turned off. Kinda zen and relaxing"
- P709: no warning when a customer is losing patience, he just leaves
- P741: order screen should tick off a burger when you make it (no feedback)
- P631: trays must be returned to their original place or the hired cashier glitches; wants a drive-thru tutorial
- P655: bug: all buns are top buns
- P672/P792/P585: griefers in public lobbies; no way to see who speaks your language
- P700: German player asks why it is rated 18 (no violence) -> CHECK German rating on store
- P747: roadmap updated 10 June 2026; "indie studio with a very small team"
- P760: devs answered by e-mail that work goes on (July 2026)
- P834: dev post about status https://steamcommunity.com/app/2916430/discussions/0/585058321637089687/
- P776 (refunded, 2 h): start is drawn out, interesting only after level 5
- P757 (McDonald's worker): "the employees are so ... useless"; customers customise burgers too much
- P800 (kr, 3 players): 9:00-21:00 = 15 real minutes; Nightmare: only 30 of 100 customers satisfied
- P797: "I only feel like an employee" (can't make own menu/specials)
- P764, P634: freedom of organisation, realism
Details full texts pos-05: P612 (14.2 h, 6 players): slow at the start with 6; "I do wish that a new item was unlocked every level rather than every other level"; one achievement needs a single-player save; P649: at closing time customers could take leftover burgers (check); P666: staff at level 5 cost $90/day for three; clock doesn't run before opening: pre-make 10-15 patties; level 30 limit; P680 "blast the 2000's pop, burn patties, run out of stock, and lose our minds"; P691 100 % in ~20 h with wife on normal; P696 "just one more day", foundation genuinely good; P712 box with only 10 cups is too small, fryer oil canister costs 70 (too dear); P720 (cn 34 h): repetition, unreliable AI staff, difficulty curve jumps mid-game; P750: can't tick off finished orders on screen, tomato icons hard to recognise, oil 70, (gamble mode wish - not for ours)

### positive-06 (P838-P999, 162 reviews; Aug - Dec 2026) READ
- Friends/co-op ~85; laughing, jobs, roles: P863 "switch roles as the days go by so the game doesn't become monotonous"; P932; P944; P978; P979 "Nice friend slop. one bored friend can bankrupt you."
- Too hard solo/need cook: ~30 (P844, P857, P862, P866, P885, P895, P913, P947, P951, P959, P961)
- "They came back" relief ~15 (P815, P818, P905, P911, P912, P950, P956, P966, P968, P971, P975)
- Works in fast food ~15 (P842, P867, P907, P918 (15 years at McDonald's: very realistic), P921 started working at McDonald's after it, P927)
- Relaxing/meditative/easy mode ~12 (P902, P915 solo feels great, P924, P927, P933, P964 easy mode <20 orders a day no pressure, staff server + busser enough)
- Addictive/satisfying rhythm ~15 (P853, P877, P939, P980, P984)
- P864 (de, joke): sign shows avocado but none is sold; no toilet brushes
- P897 "VERY CLICKY"; P973 controls wonky; P986 headache from the white counter; P988 table 7 is backwards; P987 ice animation only the first time; P985/P955 private session password doesn't work
- P962/P826: food truck wish; P956: two restaurants competing
- P997 (Finnish): net orders to deliver
- P925 1,459.7 h (tw)! 
Details full texts pos-06:
- P840: busser doesn't return trays to counter; if you forget, next day the front runs out of trays and the busser "will just jank back and forth"
- P843: wants dolly, saving mid-day (save only before/after a complete shift), cooked leftovers kept
- P858: comic 4-player story; "it's four people sharing one collective brain cell"; "someone becomes the designated fryer goblin"; "then you hit a rhythm ... everything works for approximately 90 seconds"
- P866 (5.5 h) "that's doing the work of an entire restaurant by yourself while your employees watch"
- P870 (345.9 h): only relaxed mode doable solo; restocker puts boxes in random places; chips and nuggets max 3 boxes per order not enough
- P885 (jp): bug: vegetables in tray vanish/UI shows 0 ("afterimage")
- P891 (53.8 h): trolls throw everything into the trash; permissions should be on by default or progression (shift manager...); likes automated money (instant cash, one click); front counter and drive-through feel different
- P921 (jp, efficiency): tray-return bin takes rubbish without bags; customers eat and pay for buns only if the other items are perfect (with complaints); all but drinks and ice cream can be pre-made; fries keep temperature in the fryer basket; spatula only for flipping - hold a patty container/tray to pick up directly from the grill; "started working at McDonald's"
- P925 (1,459.7 h!): rooms from countless full ones to fewer than 20, sometimes none; players joining mid-way can't see orders on the screens; wish for chat translation
- P931: can't take sauce off a burger; tutorial at every unlock wanted; first-day end not understood: computer must be switched off?, all guests gone, truck gone; day can't end while a client is in the toilet or truck still there
- P934: temperature of ice/drinks off option wanted; new engine migration
- P940: "single player is an afterthought"; difficulty only raises number of customers rather than adding mechanics
- P965 (Asperger's): "perfect for setting up routines"
- P976 (de): comic; money goes only back to shop; voice chat changes to barracks tone; respect for real staff
- P982: 16.2 h all 11 achievements
- P992: supportive; don't bully devs
TOTAL READ: 1,032 negative + 999 positive = 2,031 review texts (all portions). 

## WEB RESEARCH (all read 2026-12-25 with gm)
- STORE PAGE https://store.steampowered.com/app/2916430/Fast_Food_Simulator/ : 86 % overall; recent 30 days 85 % of 99; English 84 % of 4,596; Early Access planned "approximately 6 months to 1 year" (began 10 Dec 2024 -> now over 2 years); price may go up; AI disclosure: "The game does not contain AI-generated content. AI-generated content is used just for Steam Images."; tags: Simulation, Online Co-Op, Cooking, Multiplayer, Management, Co-op, Indie, First-Person, Singleplayer, 3D, Job Simulator, Realistic, Early Access, Immersive Sim, Character Customization, Psychological Horror, Funny...; UI+subtitles in 22 languages, NO full audio in any language listed; winter sale 35 % off until 4 Jan; bundles with Wrap House Simulator, Restaurats, Cooking Simulator. This PC's store shows a lower regional price (7.99/5.19 USD); US price 14.99/9.74 (Steam API facts).
- OFFICIAL SITE https://noceilinggames.com/ and https://noceilinggames.com/game-detail (roadmap with all versions; 14 pictures up to 1600 wide); contact page: key@, contact@ e-mail, no press kit to download. Later: "Cleaning · More customization · Box trolley"; next: Cook, Burger Maker, UI Rework, Winter Season. Launch version list: Drive-Thru, co-op up to 6, AI server + busser, coffee machine, character customization, manager's office, burger labeling, order receipts, customer feedback, color blindness accessibility, adjustable day length, FOV 70-110, sprint, restroom, option to disable collision.
- TRELLO board: robots.txt refuses.
- PRESS: Nerdy Bird Games 2024-12-19 https://nerdybirdgames.com/2024/12/19/fast-food-simulator-early-access-review-lets-ketchup-over-a-burger (no score; tutorial 5-10 min, names the restaurant first; burning patties frustrating at first; day measured by popularity; end-of-day scoreboard with earnings, profit, stats; food looks good enough to eat; no frame drops; "voice acting is your run-of-the-mill simulator style"; crowd murmur sets the scene; few bugs; "the ice cream machine always works" joke; playing with others "just hilarious")
- PRESS: Comfy Cozy Gaming preview 2024-12-30 https://www.comfycozygaming.com/?p=5447 (solo, Easy; customers never lose patience but "stiff the bill" if order is wrong; days 8 minutes; perishables incl. ketchup cans must go in fridge/freezer; makes 12 burgers (patties?) before opening; server+busser at level 5 = 60 $/day; "watcher" program on the computer says it has no application yet - creepy; one level per day on easy 8 min; "nothing extremely revolutionary ... pretty solid for the genre")
- PRESS: Bleeding Cool 2024-12-14 https://bleedingcool.com/games/fast-food-simulator-has-been-released-into-early-access (news)
- PRESS/DB: Gamepressure https://gamepressure.com/games/fast-food-simulator/z46b6f ("independent Turkish studio"; Unreal Engine; 86 % of 10,220; AI summary of reviews 30 Oct 2025: says drive-thru at level 10)
- game8.co, dotesports.com refused.
- PRESS JP: Automaton 2024-12-11 https://automaton-media.com/articles/newsjp/fast-food-simulator-20241211-321384/ : Prologue ~4,000 reviews, 92 % positive; EA start: peak ~4,500 concurrent players on day one (SteamDB via Automaton); first 130 EA reviews 94 %; 1,530 yen with 10 % launch discount (1,700 yen normal); real burger-shop workers say it's realistic; "happy to work for no pay" jokes
- PRESS JP: Game*Spark 2024-12-11 https://www.gamespark.jp/article/2024/12/11/147688.html : 5th in SteamDB trending new releases behind Path of Exile 2, Marvel Rivals, Delta Force, Indiana Jones
- PRESS JP: Denfaminicogamer 2024-12-11 https://news.denfaminicogamer.jp/news/2412112a : list of EA additions (cheese, onion, nuggets, nugget box, chicken patty, mustard, coffee, milk, coffee cups, drive-thru bag; permission settings; new customer sounds; restaurant name text styles); widget on page: IGDB 63; 30-day peak concurrent 479 (read 2026-12-25)
- PRESS JP: Famitsu "Totteoki Indie" 2026-10-11 https://www.famitsu.com/article/202610/90664 (best press article; no score): 
  * order monitor; click register -> receipt -> onto tray; customers sit down by themselves
  * wall sticky notes start tutorial MOVIES (in English)
  * opened condiments and fresh food must go into the fridge or are thrown away next day
  * drinks syrup stored in another place, change when empty
  * ketchup/mayo: big catering cans -> filled into squeeze bottles
  * carry burger to guest: guests are unbelievably happy; good service = TIPS
  * open 9:00-21:00, after closing work go home -> day's balance shown
  * only 2 burger kinds: hamburger and double burger (single/double patty), no shop expansion: the work is in the arrangement of each burger; guests name number of lettuce leaves (2), onion slices (3), pickles (4), squirts of mayo (3)
  * patties never go off the same day, but not kept overnight; doneness shown as number, burnt patties make guests angry
  * wrong order = big drop in popularity; ice cubes also counted ("number of times ice is put in")
  * sign colours choosable incl. rainbow; shop name free
  * character looks/outfits customisable
- GUIDES GamerBlurb (Dec 2024, launch version): 
  * beginner https://gamerblurb.com/articles/fast-food-simulator-beginner-tips-and-guide : 6 patties at a time; flip; >120 % burnt; buy 2-3 patty boxes, 2 wrappers, 1 bun stack at start; ice before drink; ice cream dispenses immediately
  * hiring https://gamerblurb.com/articles/how-to-hire-and-use-employees-in-fast-food-simulator : level 5; PC > Management > Hiring; $2.5 per hour each (12 h x 2.5 = $30/day - agrees with $30/day each and $60 for two); server carries, busser cleans tables, returns trays (to tray-return?), collects money; status Unready -> E -> Ready
- roonby.com refused (robots).
- PROLOGUE https://store.steampowered.com/app/3099020/Fast_Food_Simulator_Prologue/ : released 7 Oct 2024, free, up to 4 players, "Level capped to 15", frying+cooking, drink + ice cream machine, text+voice chat, 17 languages; English reviews 92 % of 1,498; "no longer available on the Steam store" (read 2026-12-25). Same AI disclosure (Steam images only).
- PLAYERS SteamCharts https://steamcharts.com/app/2916430 (read 2026-12-25): all-time peak 6,154 (Dec 2024); avg/peak per month: Dec 2024 2,725/6,154; Jan 2025 2,151/5,004; Feb 1,386/3,396; Mar 1,139/2,690; Apr 740/1,682; May 622/1,440; Jun 704/1,585; Jul 613/1,523; Aug 534/1,040; Sep 385/763; Oct 709/1,768; Nov 480/1,109; Dec 462/1,071; Jan 2026 482/1,110; Feb 420/1,085; Mar 402/1,167; Apr 381/1,032; May 290/610; Jun 219/449; Jul 280/570; Aug 209/513; Sep 187/551; Oct 193/417; Nov 2026 192/615; last 30 days 205/489; 24-h peak 283.
- Discord page: 22,040 members, 5,273 online (read 2026-12-25) https://discord.com/game/fast-food-simulator-1293377444958699622
- PCGamingWiki https://www.pcgamingwiki.com/wiki/Fast_Food_Simulator : stub; Unreal Engine 5; one-time purchase, no microtransactions.
- Refused: trello.com, game8.co, roonby.com (robots), dotesports.com, igdb.com, mobygames.com, steamdb.info; gamalytic needs JavaScript. steamcommunity.com pause until 01:34.
- Pictures added: c041-c048 official roadmap (noceilinggames.com/game-detail), c049-c052 Comfy Cozy Gaming, c053-c055 Nerdy Bird Games, c056-c058 GamerBlurb (own screenshots). Famitsu pictures too small (436 px).
- SALES ESTIMATES (none official): Raijin https://raijin.gg/app/2916430/Fast_Food_Simulator (24 Dec 2026): 204.9K copies, 1.8 M USD gross (medium confidence), 274,014 wishlists, 37,949 followers, 86 % of 10,220 reviews, US price 14.99. SteamSpy https://www.steamspy.com/app/2916430 : 200,000-500,000 owners, playtime average 7 h 11, median 5 h 12 (figures partly old, "data recovery"). PlayTracker https://playtracker.net/insight/game/103150 : ~852K players (+-85K), average 7.5 h, median 5.5 h, 4.1 achievements on average - far higher than the others, treat with care. Search result: SteamDB all-time peak 6,172 on 15 Dec 2024.
- PlayTracker "players also liked": Supermarket Simulator 23 %, House Flipper 2 16 %, TCG Card Shop Simulator 16 %, Farming Simulator 22 15 %.
- Developer page Steam: 6,304 followers. LinkedIn refuses.
- BURGER SHIFT: TEAM RUSH https://store.steampowered.com/app/3804930/ : Nova Telum Studio, 11 Sep 2026, up to 8 players, 87 % of 66 reviews; store text and system requirements almost the same wording as Fast Food Simulator ("Run the world's most chaotic fast food joint!"); English full audio. Players claim same devs -> NOT proven.
- FAB asset "Fast Food Restaurant" https://www.fab.com/listings/73e1db26-54d7-43b0-b7a7-a61a6e8771fb : "highly detailed and authentic assets, for creating your own fast food restaurant, including ... furniture, kitchen equipment and food"; adjustable colour, dirtiness, edge wear; update 1.1 added single fries, nuggets, melted cheese, cheese slice, uncooked beef patty, precooked chicken patty; tags Freezer, Kitchen, Toilet. Compare pictures!
- GAMEPRESSURE says independent Turkish studio. No interview found (searched EN + TR).
- SCORE: Nerdy Bird Games 8/10 (score only in a picture at the end of the review, seen c055)
- PICTURES SEEN (c001-c058), remarks: c013 (pickle woman) and c028 (rude sign), c015, c026, c030, c055 = leave out. 
- MARKET PRICES read from c048 (official roadmap picture, version 0.3.0, "Cheap Market"): Mayonnaise 29.25 (x1), Pickles 17.50 (x14), Ice cream cups 27.00 (x20), Onion 56.00 (x40) or 33.60 (x24), Tomato 36.00 (x30) or 18.00 (x15), Paper bags 20.00 (x20), Frying oil 70.00 (x1), French fry cups small 15.00 (x20), Frozen french fries 24.00 (x4), Mustard "Level 17 Required"; frozen chicken patties, fry cups medium, coffee cups locked. Categories: Sauce, Vegetable, Packaging, Frozen, Other.
- DESKTOP (c052, Dec 2024): apps Market, Management, The Watcher; "Start" button; clock.
- ORDER at till (c050): "Customer's Order / Requirements: patty x?, bun x?, ketchup x? / Total $11.88"; prompts Confirm (left mouse) / Cancel (right mouse).
- Sodas on the machine (c049): SplashCola, (Light Splash Cola), Youma (lemon-lime?), ICE, Youma (other), Mizu Water, Hoop - 6 flavours + ice lever. Look closer.
- TOOLTIPS: "Beef Burger Patty: Top Doneness 75%, Bottom Doneness 0%, Melting Cheese: No Cheese"; "Fryer Basket: Quantity 120, Doneness 102%"; "Light Splash Cola Fullness 100%" (BIB); "Burger Wrapping Paper: [E] Wrap Burger, [LMB] Remove Ingredient, [RMB] Take".

## SEEN IN PICTURES (facts read off the screen)
- HUD top right: dark pill with Popularity bar (grey fill) + emoji (neutral, smile, laughing, starry eyes, sunglasses = max), Level bar, green $ money; below a pill with the clock (AM/PM or 24 h by language); small white circle crosshair; bottom right prompts with red mouse button icons; from 0.6.0 round minimap under the clock (c022).
- Till (c050): title "Customer's Order", "Requirements": patty x1, bun x1, ketchup x1, "Total $11.88" at level 3; Confirm (left mouse) / Cancel (right mouse); receipt printer "ThermoPrint" beside it; touch till outlined in light violet when aimed at.
- Kitchen screen (c049, Dec 2024): blue bar "Customer Orders", tick boxes "Drive Thru" and "Other"; entry "Table No. 17 / person icon / 08:11 PM / $17.12": Hamburger ketchup x3; Water ice x2. (c001) "Table No. 1": Chicken Burger lettuce x1, mayo x1, mustard x2, onion x2, pickles x4; Vanilla Ice Cream; French Fries (Small) = $29.62 or so.
- Soda machine "SodaFlow" with light sign "SplashCola": 6 buttons SplashCola, Light SplashCola, Youma (lemon), Youma Berry, Mizu Water, Mr. Hoop (grape) + ICE lever; paper cups in blue/green/orange splash pattern, white lids.
- Drive-thru board (c034) + 8 ceiling screens (c002): THE BIG ONE 4.99 "Limited Time Only"; Double Cheeseburger 4.99, Cheeseburger 3.99, Chickenburger 2.99, Hamburger 1.99, French Fries S/M/L, Chicken Nuggets 6 pieces 1.99; Combos 3.99 / 4.99 / 6.99 / 7.99; Cold Drinks (Soft Drinks, Mizu Water, Iced Coffee), Hot Drinks (Premium Roast, Latte, Mocha, Hot Chocolate), Desserts (Frosted Sprinkle Donut, Frosted Chocolate Donut, Vanilla/Choco/Strawberry soft serve), Salads & Sides (Caesar, Italian, Onion Rings, Cheese Balls). It is only decoration: many dishes aren't in the game and prices aren't those of real orders (11.88 for a hamburger with ketchup).
- Kitchen: 2 long steel prep tables with raised shelf, black trays for pickles/tomato/lettuce/onion/cheese, black flat trays for 6 patties, wrapper stack with print, squeeze bottles red/cream/yellow, bun bag of 12? with pink arrow "Burger topside", griddles (3 knobs each), fryer brand "Zeddemore" red badge, waste-oil pot black, green FRYING OIL can, sink, upright fridge, PC tower + monitor "PROPHAUS", hanging monitors "Nakamura", extractor hoods, white tiles, orange-brown terracotta floor tiles, yellow sticky notes with "?" (tutorials), fire extinguisher, metal bin.
- Front: white counter with red panels + chrome strips, yellow ceiling piece with round lamps, 2 tills, coffee machine with 2 bean hoppers, "Soft Cream" machine with 2 levers (vanilla white, strawberry pink), ice cups purple/orange splash with blue spoon, fries cups dark red in S/M/L, nugget box orange "Crispy Outside Juicy Inside Spice Mix", milk bottle, coffee bag yellow, brown coffee cups with lid; 7-8 trays with numbered receipt; wall lettering "Premium Coffee, Family&Friends, Famous Sauce, Burger, Always Nice Fries, Avocado, Pickles, Pepper".
- Dining room: 21+ numbered tables (numbers up to 21 seen in c059), red leather booths, wood tables, OPEN neon sign, big windows; two wall/furniture styles (stone tile floor / brown brick floor in the 0.4.0 set).
- Back: walk-in cold room with thermostat panel, 3 fans, shelves; store shelf; blue lockers = character editor; red EXIT door; behind: dumpster + black barrel for waste oil. Restroom: blue cubicles, marble floor, hand dryer.
- Outside: brick building with dark red awnings and neon name, car park, delivery truck (white box truck), drive-thru lane with intercom "Order here" + board; pines, mountains, wind turbines; town: United States Post Office, wash-&-dry laundry, petrol station "FASTOIL", hotels/flats; orange motorbikes with orange delivery box.
- Characters: realistic MetaHuman-like/realistic heads, stiff faces, knit sweater, striped aprons, headset.
- c059 = "mysterious screenshot" in the 0.7.0 post: dining room in dark blue light seen from behind the counter; blurred at the top a blue bar left, a red bar right, a red timer 0:04 and four icons -> guess: a versus/competition or timed event mode.
- Level steps seen: ice cream at level 11 or below (c027), fries at 15 (c033), onion/tomato/lettuce/pickles + chicken patties at 19 (c011), all at 26 (c001).
- LEVELS from reviews: ketchup level 3 (N73), staff + drinks level 5 (N476, P947, GamerBlurb, Comfy Cozy), drive-thru + fries level 15 (N73, N322, N375, N443, P447...), mustard level 17 (official market picture c048), cheese level 25 (N33, N73, P517, P194), last item (nuggets, P606) about level 30, nothing after (N855 "16 out of 30"). Pictures: lettuce, ketchup, mayo owned at level 7 (c025, c051); drinks at 6 (c049); ice cream at 11 (c027); onion, tomato, pickles, chicken patties at 19 (c011).
- Drive-thru is switched on at level 15 "without any notification" (N855).

## SIMILAR GAMES (Steam store pages read 2026-12-25; prices = this PC's regional store, normal price before discount)
| Game | id | Dev / Pub | Released | Reviews (English or all) | Last 30 days | Players | Price here | Notes |
- Cooking Simulator | 641320 | Big Cheese Studio | 6 Jun 2019 | 85 % of 8,656 EN | 84 % of 78 | 1 | 10.49 | 80+ recipes, 140+ ingredients, physics, sandbox mode, career, perks and skills; can blow up oven, throw knives, fire extinguisher; no full co-op
- Cooking Simulator 2: Better Together | 2455360 | Big Cheese Studio | 31 Mar 2026 | 50 % of 891 all (Mixed) | 71 % of 35 | online co-op | 17.8? (12.49 with 30 % off) | Blueprint system to make own recipes, guests with personalities, apartment, sandbox mode, chef look editor
- PlateUp! | 1599600 | It's happening / Yogscast, Gamersky | 4 Aug 2022 | 96 % of 12,884 EN | 92 % of 317 | 1-4 local + online, Workshop | 10.49 | 15-day runs, procedurally generated places, buy + place appliances between days, conveyor automation, franchise
- Overcooked! All You Can Eat | 1243830 | Team17, Ghost Town Games | 23 Mar 2021 | 70 % of 1,733 EN | 74 % of 145 | local+online co-op, PvP, cross-play | ? | 200+ levels, 80+ chefs
- Supermarket Simulator | 2670630 | Nokta Games | 19 Jun 2025 (full) | 92 % of 34,837 EN | 87 % of 392 | up to four friends online | 9.99 | set prices, hire staff, expand, shoplifters, online orders you deliver, layout design
- Supermarket Together | 2709570 | DeadDevsTellNoLies | 9 Aug 2024 | 94 % of 36,447 EN | 93 % of 1,506 | up to 16 | free | 300+ products, 18 employees with names + levels + 7 roles, franchise points, difficulty grows with player count
- Kebab Chefs! - Restaurant Simulator | 1001270 | Biotech Gameworks / Flagship Interactive | 11 Jun 2026 (full) | 79 % of 1,642 EN | 93 % of 138 | up to 4 | 8.29 | create a menu, design signboard and decoration, pub (alcohol -> not for ours)
- Wrap House Simulator | 3533100 | Broken Lyre Entertainment, Wendigo Games / PlayWay | 29 May 2025 | 87 % of 722 EN | 92 % of 50 | up to 6 | 4.99 | prestige, VIP guests, food critics, versus mode; bundle with Fast Food Simulator (bundle 61595)
- Pizza House Simulator | 4132330 | Broken Lyre, Wendigo / Devotion Interactive | 19 Aug 2026 | 88 % of 666 | 95 % of 122 | up to 6 | 5.99 | stretch dough by hand, weather, crises, automation, "systems balanced for singleplayer", Twitch; loans + stock market + gambling -> not for ours
- Restaurats | 2870920 | toR Studio / Polden | 7 Nov 2025 | 88 % of 1,718 | 75 % of 28 | co-op | 10.45 | rats, throw food at guests, roguelike; bundle with Fast Food Simulator (bundle 61247)
- Happy's Humble Burger Farm | 1433340 | Scythe Dev Team / tinyBuild | 3 Dec 2021 | 93 % of 1,723 | 81 % of 11 | 1 | 10.49 | night shift horror, story, 3 infractions = punished, events: fire, trash, rats
- Happy's Humble Burger Cult | 3453910 | Scythe / tinyBuild | 16 Jul 2026 | 86 % of 644 | 96 % of 50 | 1-4 | 6.29 | co-op cooking horror, 6 restaurants, 35+ modifiers, quota + escape; game listens to mic; incantations/ritual -> not for ours
- Drive Thru Simulator: Prologue | 3062050 | Red Axe Games | 28 Apr 2025 | 38 % of 139 | - | 1 | free | place stations anywhere, mop; blackjack mini game -> not for ours
- Drive Thru Fast Food Simulator | 4434860 | Play Games | coming soon | none | - | 1 | - | not out
- Burger Shift: Team Rush | 3804930 | Nova Telum Studio | 11 Sep 2026 | 87 % of 66 | | up to 8 | | see above
- Bundles with FFS on its store page: "Wrap House x Fast Food Simulator" (61595), "Fast Food Simulator + Restaurats" (61247), "Fast Food Cooking" (68750, with Cooking Simulator).
- Papa's Burgeria (Flipline Studios): order station, grill station (drag patties, flip), build station (stack in order), tips buy upgrades; To Go version: tap many burgers to flip at once, bin slider, station buttons in screen corners; 60+ customers, 50+ achievements (App Store listing via WebSearch; page itself still to read).

## MORE WEB (2026-12-25)
- German store page (cc=de): 14.79 EUR normal, 9.61 EUR with 35 % off; no age rating box shown (no USK/PEGI/ESRB on store page EN/DE).
- wittyza.pages.dev/posts/beginner-tips-for-fast-food-simulator (5 July 2025; looks like a re-post of a bigger site's guide, name of a freelance writer): not hurry to open, 9 pm time freezes again; cooked burgers don't go bad within the day; fries only packed on the warmer; ice cream + drinks don't last; tomato, lettuce, meat left out overnight disappear; guests wait "a few minutes"; tray + money left on table; no free seat = guests leave dissatisfied; 100-120 % safe, over 120 % burnt; stagger patties by 2 s; one large order a day.
- coolmathgames.com Papa's Burgeria guide (2023-02-09): three stations; rare/medium/well-done; warmer slot; decorations make waiting guests more patient; heat lamp, flip timer, doorbell as upgrades; centre the toppings.
- gamegeeker.com 403; flipline.com 403; apps.apple.com pause until 01:31.
- Simulation Daily (press, news only, 4 articles read): Jan 2025 "future content" (https://simulationdaily.com/news/fast-food-simulator-future-content): No Ceiling Games were "newly founded", had legal things to do in December, EXPANDED THE TEAM after release and had to learn to work together, so updates were slow; Refilling Soda Machine sneak peek; Market + Computer UI redone; more AI workers, controller, then cross-play; AI only used for the Steam artwork because cost-effective, not for in-game assets; plan to hire a real artist; hadn't received Steam earnings yet in Jan 2025. 0.4.0 article: three renovation sets = sleek white and blue / retro / calming red and wood; base design made more modern; clock in the kitchen now works; chicken patties one at a time; hide tutorial notes; traffic + parked cars renewed; restocker salary bug (they earned nothing before). 0.5.0 article: trash bags, filters saved, scroll monitor without focusing, new monitor by the fry warmer, sort unlocked products by category. 0.3.0 article: ban list, AI Restocker, BIB rack, pause, day+difficulty in lobby list, day duration limit up to 15.
- wittyza money guide (15 July 2025, https://wittyza.pages.dev/posts/fast-food-simulator-how-to-make-money): until level 3 only buns, wrap, patties = only plain hamburger or double hamburger; keep 5-6 ready on trays; keep some unwrapped for sauces; level 5 unlocks 2 staff (busser, server), "server more useful early"; unhappy guest = no XP, slower level, fewer guests; CUSTOMERS START ORDERING A NEW ITEM THE DAY AFTER YOU UNLOCK IT (even if you didn't buy it) - new items are shown in the END-OF-DAY SUMMARY, easy to miss; spread trays out, you can't put food on a pile of trays; skip a ticket when overwhelmed; hourly paid staff. (answers the open question: unlocked = can be ordered; matches N398, N899, N855.)
- xboxplay.games money guide: page shows no text for programs.
- PlateUp press: TheGamer review 3.5/5 (https://www.thegamer.com/plate-up-review-pc/): 1-4 players, 15 days, profits -> upgrades, own layout ("every layout disaster is of your own making"), "Solo play is designed to be easier than multiplayer", new menu/layout every five days, three players seemed best, automation later takes pressure off; hard, "divisive"; colour of steak hard to read. GameSpew impressions 2022-08-08 (https://www.gamespew.com/2022/08/plateup-impressions/): one missed guest = game over; decoration keeps waiting guests happier; "rather basic in design" but charming.
- Happy's Humble Burger Farm press: Prima Games impressions (https://primagames.com/gaming/happys-humble-burger-farm-impressions-cook-serve-atrocious): two minutes per order, one order at a time; nothing shows how long patties take; appliances switch off at random; three infractions; game explains nothing; "tedious and aggravating"; compelling world and lore. (via WebSearch: OpenCritic average 69, Destructoid 9/10.)
- Cooking Simulator 2: vaporlens.app summary of Steam reviews (AI-made summary site; https://vaporlens.app/app/2455360/...md): praise = smooth fun gameplay, quick bug fixing, easier than the first; complaints = heavy optimisation trouble (stutter, freezes), save loss, multiplayer bugs, price 24.99 too high, "Not for solo players". US price 24.99.
- Overcooked 2 (via WebSearch snippets only): throwing ingredients adds strategy + chaos; made for multiplayer; gimmick kitchens.
- Corner Kitchen Fast Food Simulator | 3357250 | Purple Heads Games | 4 Mar 2025 | 85 % of 421 all | single-player (no co-op named on page) | -45 % now | worker types: Runner, Chef (refills own station), Cleaner, Cashier; second floor, extra tills, paint walls/floors, rename restaurant, own signboard, customer reviews; AI-made 2D art + voices. (= has exactly the staff + building freedom that FFS solo players ask for)

## STATE (01:20): all notes re-read after summary. Sources done: reviews, press, guides, similar games. OPEN: steamcommunity.com after 01:34 (discussions 585058321637089687, 599642168640931396, 4628105688914147602, 598515152383413019, 824829891349377165, 598522105087177379, 830448327606739248, 599642060902909852, 598514132636967398, prologue app/3099020/discussions/0/6306822807244270633, guides list), apps.apple.com after 01:31 (Papa's Burgeria), more pictures.
- Developer quotes (news.md): 2025-01-28 "At first, we never thought/planned AI workers for the game... the restaurant business will never be fully automated"; "as we're newly founded, there was tons of legal work"; AI art "because of financial impossibility"; 2024-12-14 trolls "hiding burger flippers", then "hiding Burger Trays under the freezer shelves"; 2025-09-23 "it was never abandoned" status post; 2026-10-20 apology, engine moved 5.3 -> 5.5 -> 5.8 because of "navigation/navmesh bugs, non-stop editor instabilities and performance issues".
- Official roadmap page: "traffic and crowd system for open world"; "drivable vehicles"; Cook + Burger Maker "already on the hiring screen as Coming Soon"; "FOV Setting 70-110"; "Option to disable collision".
- HIDDEN ACHIEVEMENTS (found!): names + % from wemod.com achievements page (https://www.wemod.com/en/cheats/fast-food-simulator-trainers/achievements): Frostbite 43 %, Drink Roulette 4 %, Lactose Intolerant 1 %. How (KosGames 2024-12-23, https://kosgames.com/fast-food-simulator-how-to-obtain-hidden-achievements-55543/): Drink Roulette = mix all drinks in one cup and serve it; Lactose Intolerant = coffee cup 100 % milk from the frothing jug, serve it. Frostbite: how not stated; guess = shut in/staying in the walk-in freezer.
- Tracker sites refused: steamhunters (robots), trueachievements/truesteamachievements, completionist.me, achievementstats, exophase (403). wasdland 403. gamebrain.co shows the OTHER game (1433960).
- EA answers on store page: "6 months to 1 year"; "The sale price may increase depending on the size of the content to be added."; EA = "basic restaurant management such as taking orders, serving drinks, making burgers" + character + restaurant customization.
- FRYER (KosGames fryer guide 2024-12-25, https://kosgames.com/fast-food-simulator-fryer-guide-55567/): every basket raises oil contamination by 12.5 % (= 8 baskets per filling); near 100 % replace; the waste-oil can takes 50 % of a fryer at a time = two trips; empty it at the waste oil barrel beside the big dumpster outside; pour one whole oil can to refill; oil can may stay outside overnight; fries must be tipped into the fries warmer or guests complain about the temperature, take them last; nuggets + chicken patties need NOT be kept warm. (oil 70 $ / 8 baskets = 8.75 $ per basket, my calculation)
- TOOLTIPS from KosGames pictures: c062 "Soda Cup: Fullness 43 %, Soda: Mixed, Ice 0/2, Temperature 6.6C / 43.9F" (max 2 portions of ice); c063 "Coffee Cup: Coffee 0 %, Milk 100 %, Temperature 25.0C / 77.0F"; milk bottle, steel frothing jug, coffee bag, stacks of cups; c064 fries warmer brand "HeatCo", 6 slots left for ready packs + open tray right for loose fries, hood "Caution hot surface", "Doneness 124 %"; c065 fryer with 4 baskets (red handles), oil tooltip "Total volume 50 %, Saturation 62 %", black waste oil can; c066 waste oil barrel + dumpster against brick wall, level 34, sunglasses emoji; c067 three green FRYING OIL cans on the counter by the drive-thru window (till + printer there). Good pictures: c062-c067.
- GAMERANT is the original of the two "wittyza" guides - cite GameRant: https://gamerant.com/fast-food-simulator-beginner-tips/ and https://gamerant.com/fast-food-simulator-how-make-money/ (Dec 2024) + database page https://gamerant.com/db/video-game/fast-food-simulator/ . All facts noted under wittyza are confirmed there.
- NEW PICTURES c068-c077 (GameRant, 1920x960, launch version, small site mark in the corner; all good): c068 kitchen screen with one order "Table No. 17, 09:56 AM, $19.38, Double Hamburger" (monitor brand Nakamura); c069 prep table level 1: 2 flat trays x 6 patties "Top 100 %, Bottom 100 %, Melting Cheese: No Cheese", bag of buns with pink arrow label "Upside", 3 stacks of grey bun crates on the lower shelf, wrapper stack, yellow "?" note, HUD level 1, $310.56, 09:00 AM; c070 griddle with ~12 pink patties, tooltip "Top Doneness 81 %, Bottom 0 %" (the side you see is still pink), spatula lying on the plate, 3 knobs + 3 red buttons, open card box + black trays with raw patties; c071 table 17 after the meal: tray with crumpled wrapper + receipt 17, dollar notes on the table, level 2, 02:12 PM, prompt "Put"; c072 upright freezer with 6 boxes with cow + snowflake "Frozen Beef Patties, Quantity 2", [E] Open Box, [LMB] Take; c073 lobby list: Name / Number of Players (2/5, 3/4, 1/6...) / Ping, buttons Refresh, Back, Create, Join Private Game, Join; c074 OPEN neon sign on the glass door, "[LMB] Close Restaurant", 09:03 AM (clock starts); c075 Market, "Cart": Burger Wrapping Papers 3 (Max), Burger Buns 2 (Max), Burger Buns (small) 4 (Max), Frozen Beef Patties 6 (Max), Balance $871.56, Total -$561.00, Remaining $310.56, Purchase; c076 lone guest in grey suit eating at table 16, 09:00 PM, dusk, level 3, $630.72; c077 the two level-5 staff in striped aprons with grey caps, red booth, brick pillar, $842.99.
- MARKET LEVELS readable behind the cart (c075, enlarged): Frozen Beef Patties (x18) $63.00 (= 3.50 each); Frozen French Fries (x4) Level 15 Required; Onion (x40) Level 12 Required; next cards in the same row: Level 7, Level 9, Level 23, Level 25 Required (item names hidden).
- MARKET ORDER by level (c048, 0.3.0 lists "by level order"): ... Mayonnaise, Pickles, Ice cream cups, Onion (12), Tomato, Paper bags, Frying oil, French fry cups small, Frozen french fries (15), Mustard (17), Frozen chicken patties, French fry cups medium, Coffee cups ...
- Order prices seen: hamburger + 1 ketchup 11.88 (c050); double hamburger plain 19.38 (c068); hamburger + 3 ketchup + water with 2 ice 17.12 (c049).
- WebSearch budget of the whole team used up at ~01:08; later again possible (100 per hour).
- ASSET PACK COMPARISON (done, my own): c078 = title picture of the Fab pack "Fast Food Restaurant". It shows the SAME wall lettering (Avocado, Enjoy!, Pickles, Pepper, Always Nice Fries, Burger, Premium Coffee, Family&Friends, Fresh, Farm Owned, 100% Beef), same menu boards (The Big One "Limited Time Only", Our Grand Selection), red counter with chrome strips and white top, SplashCola machine, coffee machine with 2 bean hoppers, two black tills, moulded wooden chairs, slate floor, half-height wood panels as the game (c002, c024, c074). => base restaurant clearly built from this pack (own comparison, not confirmed by the developer); game changed: yellow instead of red ceiling piece, more boards. Explains why the boards offer donuts/salads/combos that don't exist in the game. Don't keep c078 (not a picture of the game).
- nexusmods.com 403.

## ADDED 01:55 (all 13 files written 01:50, check = form complete; now improving)
THEGAMER (found through its tag page https://www.thegamer.com/tag/fast-food-simulator/ ; six guides, launch version December 2024, all read in full):
- coffee guide https://www.thegamer.com/fast-food-simulator-coffee-milk-unlock-how-to/ : coffee + coffee cups unlock "after hitting level 20"; MILK = level 23. Two bean containers on top of the machine; beans stay in the machine overnight, packs can stand anywhere. Press cup on the screen once = 70 %, twice = 100 %. Order "1x coffee beans" = one press; doubleshot "2x" = 100 %. With milk: milk into the frothing jug, press the jug icon, cup on the counter, pour as many portions as ordered ("2x" = twice), THEN coffee on top. No tutorial in the game for coffee. Make it last, it gets cold.
- storage guide https://www.thegamer.com/fast-food-simulator-store-items-cabinets-cold-guide/ : ANYWHERE: tomatoes, onions, lettuce, pickles (whole), buns, soda/coffee/ice cream/fry cups, coffee, paper, oil, paper bags, nugget boxes, unopened sauce cans. COLD: frozen patties/chicken/fries/nuggets, milk, beef patty containers, cheddar cheese, ingredient containers, opened sauce cans. Snowflake on the packaging = cold. Two refrigerators in the kitchen + cold storage room near back door; shelf just outside the cold room.
- drive-thru guide https://www.thegamer.com/fast-food-simulator-drive-thru-orders-tutorial-guide/ : after level 15; accept on screen by window, car then drives to the window; one paper bag for everything; receipt not needed in the bag; old receipts vanish next day or bin.
- fries guide https://www.thegamer.com/fast-food-simulator-make-french-fries-guide/ : buy oil, small cups, frozen fries; 1 can of oil fills HALF of the station = 2 baskets; 2nd can for the other half; a box of frozen fries fills up to 4 baskets; 2 baskets = about 12 small cups; 12-15 customers a day at that point (normal); doneness 95-105 is good; warmer right half loose, left half up to 15 small packs; oil gets about 25 % dirtier per batch (= 2 baskets x 12.5 of KosGames); waste can 50 % at a time.
- servers guide https://www.thegamer.com/fast-food-simulator-servers-not-working-fix-guide/ : receipt must lie on the tray; mark complete; server carries even a wrong burger; label is only for you; if the guest left, the receipt expires and the tray can't be marked; cure: move receipt + food to another tray.
- beginner tips https://www.thegamer.com/fast-food-simulator-beginner-tips-tricks-guide/ : infinite prep time at 9; order new ingredient at once, guests order it next day even if not bought; both workers together 60 dollars a day; max 6 patties (tray holds 6); CANCELLING an order is less bad than a wrong one; wrong burger is still eaten if the patty is well done; tidy before closing.
Not found: gameplay.tips, steamah, steamsolo, magicgameworld, gamewatcher, gamingph tag pages (404); naguide 522; keengamer refuses; pcgamesn robots; Metacritic page of that address = another game (Fast Food On The Beach!); OpenCritic number was a guess and led to another game.

## MARKET LIST COMPLETE (read off TheGamer pictures c084, c096, c099, c108; launch version December 2024)
Frozen Beef Patties x18 63.00 L1 | Burger Buns x24 18.00, x48 36.00 L1 | Burger Wrapping Papers x20 13.00 L1 | Ketchup 22.50 L3 | Soda Cups x20 20.00 (L5 by a review; seen in use at L6) | Lettuce x4 20.00 L7 | Mayonnaise 29.25 (L7 or 8: can in the fridge at L8, before pickles in the sorted list of 0.3.0) | Pickles x14 17.50 L9 | Ice Cream Cups x20 27.00 (L10 or 11) | Onion x24 33.60, x40 56.00 L12 | Tomato x15 18.00, x30 36.00 L14 | Paper Bags x20 20.00, Frying Oil 70.00, French Fry Cups (Small) x20 15.00, Frozen French Fries x4 24.00 all L15 | Mustard 47.25 L17 | Frozen Chicken Patties x18 L18 (price not seen) | French Fry Cups (Medium) x20 23.00 (between L18 and L20) | Coffee x2 40.00, Coffee Cups x20 30.00 L20 | Milk x4 L23 (price not seen) | Cheddar Cheese x28 L25 (price not seen) | French Fry Cups (Large), Nugget boxes (price, level not seen) | Frozen Chicken Nuggets x4 L30 (price not seen). At the end of the list two cards with a white question mark = things to come.
Max per order: paper 3, buns x48 2, buns x24 4, beef patties 6, oil 6, small fry cups 4, frozen fries 3. Check: 3x13+2x36+4x18+6x63 = 561.00 (c075) and 6x70+4x15+3x24 = 552.00 (c099): both sums right.
BILLS SEEN: double hamburger plain 19.38 | hamburger + 1 ketchup 11.88 | hamburger + 3 ketchup + water with 2 ice 17.12 | Youma Berry without ice 4.25 | hamburger + 3 ketchup + 2 lettuce + 4 pickles + drink 24.25 | small fries + ice cream 9.00 | hamburger (1 ketchup 2 mayo 3 mustard 4 pickles 2 tomato) + Youma 2 ice + vanilla ice + small fries 40.62 | strawberry ice + doubleshot coffee + medium fries 25.00 | hamburger (2 lettuce 3 mayo 4 onion) + ice cream + medium fries + drink 36.75.
OWN CALCULATION: price = 2.5 x cost of goods fits exactly: double hamburger (2x3.50 + 0.75) x 2.5 = 19.375; ketchup costs 1.25 no matter how many squirts (17.125 - 11.875 = 5.25 = drink 4.25 + 2 ice at 0.50). So plain hamburger = 10.63.
Seen in c112: thin steam over the hot grill. c104: green tick floats over a tray that is marked ready, server walks up. c110: clock shows "00:35 PM" (small fault). c086/c105: receipt tooltip lists everything. c090: warmer "HeatCo", fryer "Zeddmore". c113: fridge "SediITech". c095: guest sits in the car, label "Drive Thru 1", brown bag with the word pattern of the wall.

## ADDED 02:10: Japanese strategy wiki (unfinished, last changed 2024-12-21) https://w.atwiki.jp/fastfoodsimulator/ , pages/16.html (ordering) and pages/17.html (grill)
- Computer: press the tower on the left, it takes about TEN SECONDS to start (fits picture 090 with the turning circle); Market is the first icon. Green plus = into the cart; yellow basket top right = cart, quantity can be changed; buy at lower right.
- Lorry: open its rear doors, right click takes a box; when all is out CLOSE the doors and it drives off.
- Grill: open the carton, empty it into the patty container left of the griddle; hold the container with right click, each left click on the griddle lays one patty. Page breaks off in the middle of a sentence.

## ADDED 02:24 (web search worked for two queries, then the shared amount was used up again)
- Dengeki Online 2025-02-26 https://dengekionline.com/article/202502/34667 (Japanese): very busy, solo rather hard, with friends much easier, sprint added since the demo, start on a low step. Names toilet cleaning (no other source).
- Search result line for Steam: Frostbite = "Get locked in the freezer and feel the cold take over", about 44.7 % of players. TO CONFIRM on steamcommunity.com/stats/2916430/achievements or in discussion 598513665563473065 after 02:37.

## SECOND TEAMMATE, from 08:27 on 2026-12-25 (took over; everything above was read again)
DONE SO FAR: brief, instructions, handover, all 13 files, index, notes read; sheets 24-28 (c121-c150) looked at; the two allowed Steam guides read.
- **PATIENCE PER DIFFICULTY (found!)** Steam guide "Customer's patience guide" (Jan 2025, tested on all steps, 183 ratings) https://steamcommunity.com/sharedfiles/filedetails/?id=3411187715 :
  before the order is taken: Easy endless, Normal 2:45, Hard 2:10, Very Hard 1:50, Nightmare 1:15.
  after the order is taken until the food is on the table (clock starts anew): Easy endless, Normal 3:30, Hard 2:35, Very Hard 2:05, Nightmare 1:30.
  drive-thru: ONE clock from arrival to bag, no reset, same times as "before the order is taken".
- **FROSTBITE (found!)** Steam guide "Full Achievement Guide" (Dec 2025) https://steamcommunity.com/sharedfiles/filedetails/?id=3628801983 : text of the achievement "Get locked in the freezer and feel the cold take over."; in a multiplayer game go into the cold room, close the door behind you, wait some seconds, try to leave: figure knocks on the door. Author could only trigger it in multiplayer. A reader in the comments says it did not work for her.
  Drink Roulette = "Serve a mixed drink instead of the customer's requested beverage." (from level 5). Lactose Intolerant = "Serve a full cup of milk instead of coffee" (level 23). Happy Customers easiest on day one with about 12 patties prepared. Hoarder about level 10. Famous & Fabulous about level 29 (author). Business Growing quite a while after level 30 (author). Clean Restaurant: throw something away and take it to the dumpster.
- NEW PICTURES worth keeping: c147 (tutorial card, "hold T to skip", marker on the door, rainbow name, Portuguese), c132 (counter full of prepared bags, burgers, fries, cups, ice cream; black and white checker floor; level 21, German), c125 (whole kitchen at a glance, level 5, Korean), c149 (blue locker with the player's own profile picture, level 2), c136 (kitchen in service, level 35, 10:19 AM), c123 (chess board made of food, level 80, $17,777.60). c122 same locker idea at level 85 with $31,618.17 (shows a real person's photo: leave out). c146 blurred. The rest are doubles or jokes.
- PICTURES (08:50): dropped 026, 042, 047 (under 1280 px, little to learn) and 059 (third tower); kept c147=098, c132=099, c125=100, c149=101, c136=102, c123=103, c144=104. Now exactly 100. Must still be changed: ranges "`024` to `027`" (02), "`054` to `059`" (08-8), "97" twice in 04.

## THIRD TEAMMATE (finisher), 25 December, after 09:07
- Written into the files: patience times (01), Frostbite and achievement tips (02), 97->100 and picture ranges (04, 08), PlayTracker ids were swapped in 12 (ours is 103150, 214606 is the other game), 2 Steam guides in 12, 4 quote marks removed. Level/money claims in images/index.md checked against HUD crops: all right.
- check = form complete, 100 pictures; quotes: only the till text "Welcome! Please order here" (seen in 033).
- Advisor asked once (before hand-in); its points mended: 09-4 vote list (182 was N111, not an AI text), 08 rank table follows headings, three burgers, gap counts 8 prices / 6 levels, GameRant 12 pictures, four database pages listed (GRY-Online: no age limit). check complete: 20,507 words, 100 pictures, 62 addresses. FINISHED, handed back.
