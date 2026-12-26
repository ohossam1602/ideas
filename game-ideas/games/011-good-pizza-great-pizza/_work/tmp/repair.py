import io
import sys

ROOT = "D:/Omar Games/games/011-good-pizza-great-pizza/"
EDITS = []


def e(f, old, new):
    EDITS.append((f, old, new))


def after(f, old, extra):
    EDITS.append((f, old, old + extra))


def before(f, old, extra):
    EDITS.append((f, old, extra + old))


# ---------------------------------------------------------------- 01
F = "01-gameplay.md"
e(F, r'''| 1. Listen | The guest slides up from behind the counter and speaks. Two buttons:''',
     r'''| 1. Listen | The guest appears behind the counter and speaks (that guests slide up from below it is a guess, file 04). Two buttons:''')
e(F, r'''(Steam news, 28 Aug 2020). A tool draws the edge by itself |''',
     r'''(Steam news, 28 Aug 2020). The dough has a border of its own, so spreading wide does not spoil it (Touch Tap Play; picture 037) |''')
e(F, r'''| 6. Bake | Drag the board to the belt; the pizza goes through the oven and comes out by itself |''',
     r'''| 6. Bake | Drag the board to the belt; the pizza goes through the oven and comes out by itself. For another bake drag it back to the front of the belt (Touch Tap Play) |''')
e(F, r'''**Refusing:** since May 2022 a guest can be sent away. Since a trial in May 2023 there are also "Reject Tickets". Refusing guests whose topping you do not own does no harm (OMG.rocks).''',
     r'''**Refusing.** Story people who ask for something (the homeless man, Rufus, the robber) are answered yes or no. For ordinary guests the sources do not agree:
- The patch notes name a "Reject customer feature" with the Mother's Day event of May 2022 and, in May 2023, "Reject Tickets": a trial reward of that event, spent through the down-arrow button during the talk, which sends the guest away (Steam news, 4 May 2022 and 3 May 2023).
- An early guide says it is "completely fine to decline" an order with a topping you have not unlocked yet (OMG.rocks, undated).
- Players write that one cannot refuse (P390, 2021; N91, December 2022; N300, May 2024).

Probably only a ticket sends an ordinary guest away (guess). What refusing costs besides the ticket (mood, stars) was not found.''')
after(F, r'''In autumn 2026 the fall became "way slower" (P985).''',
      r'''
- **At zero:** not settled, the sources disagree. Two players say the guest goes: "my customer loses happiness and then leaves" (P170, July 2020), and a Turkish one that at 0 the guest leaves (N40, May 2021, translated). N697 (February 2026) still hands the pizza over with the meter probably at 0%, for a few cents of tip at best. P390 (September 2021) says a guest whose order you cannot fill "won't leave" and blocks the next one. The guides speak only of smaller tips (OMG.rocks, NationHive).''')
e(F, r'''one or two jokes or story news (picture 032); can be skipped.''',
     r'''one or two jokes or story news (picture 032); a button skips them (098).''')
e(F, r'''a day on which one topping is ordered much more. Six more in chapter 2''',
     r'''a day on which one topping is ordered much more (what day 4's festival favours is unclear, file 02). Six more in chapter 2''')
e(F, r'''19 in 2026, counting decoration sales (Steam news).''',
     r'''19 in 2026 by the announcements: 13 events with goals of their own and 6 decoration sales (own count, Steam news).''')
e(F, r'''- They come up from under the counter, mumble in a made-up voice and wait with a neutral face.''',
     r'''- They stand behind the counter (that they rise from below it is a guess, file 04), mumble in a made-up voice and wait with a neutral face.''')
after(F, r'''With about 65 dollars in the purse (090) two of them are possible: the first small win.''',
      r''' The sources differ on the day: a chapter guide of 2025 sells sausage only after day 3, mushrooms after day 5, olives after day 8 and onions after day 11 (Showgamer), while the Switch shop of night 1 in picture 090 already offers the first three. Which holds today was not settled.''')

# ---------------------------------------------------------------- 02
F = "02-content.md"
e(F, r'''| 4 | free length, needs 300 garden harvests (N398) |''', r'''| 4 | free length |''')
e(F, r'''| 5 | free length, from 14 Sept 2023 |''', r'''| 5 | free length, from 14 Sept 2023; three waits for 300 garden pieces |''')
e(F, r'''| 4 | "National High Noon" festival: ingredients free. Eleanor swaps a free pizza for a pot plant |''',
     r'''| 4 | "National High Noon" festival: what it is, is unclear. The only guide says "Use Free Ingredients" in a list of days on which some ingredients are wanted more (Showgamer, translated): probably orders with the goods owned from the start, not free material. The name may be a slip for a half day (guess: a search summary of the fan wiki, which was not read, names a day 4 news item Half and Half Pizza). Eleanor swaps a free pizza for a pot plant |''')
e(F, r'''| Topping Guide | 250 (Switch) | 125 |''', r'''| Topping Guide | not found (250 on Switch) | 125 |''')
e(F, r'''60 instead of 50 units, growing time -10% |''',
     r'''60 instead of 50 units, growing time -10%; on sale in chapter 4 after 300 plants harvested and 300 pizzas with garden goods (Gamer Journalist) |''')
after(F, r'''About 60 named people and animals are listed here; the other 440 of the promised 500 have no public list.''',
      r'''

**Who the small ones are** (the story people are described in `05-story-and-characters.md`):

| Name | What is known | Source |
|---|---|---|
| Farmer | brown beard, straw hat, orange check shirt, lilac dungarees (056); comes in chapter 2 and again in chapter 4; wants every fruit, vegetable and mushroom you have, or a cheese pizza with your fresh garden produce | NationHive; 056 |
| Nikki and Lulu | event guests; nothing but the names is told. A player names "Lulu and Nic" with delight among the game's LGBT guests (P556). **(If they are a couple: romance, not for ours; clean: two best friends.)** | TV Tropes |
| Parker McDough | your hired mascot, dances outside in goofy costumes; star of Pizza Pass 2 (2024), a mascot dance contest | TV Tropes; Steam news |
| Claire Cadenza | Parker's elegant rival in that contest; nothing more found | Steam news |
| Steve | the surfer who holds the Bonfyre Fest on the beach "the Wedge"; his guests talk surfer slang | Steam news; Gamer Journalist |
| Mayor Che | the mayor, once a famous competition surfer who stopped after a wipe-out on a reef; came to Bonfyre Fest 2025 | TV Tropes; Steam news |
| Jack O'Lanter | has a pumpkin patch that you help him promote on "Pizzagram" (autumn 2023) | Steam news |
| Valentina Alicante | Alicante's mother; likes a classic meat pizza | TV Tropes |
| Allie | Alicante's daughter; you help her make a Mother's Day present for her grandmother; with her father in chapter 5 | TV Tropes; Steam news |
| Pesto and Tomato | the sauce twins: brothers of the summer event of 2020, which brought pesto and the garden | Steam news |
| Jamison (Jami) | the winner of the players' character contest of 2023: three orders on three days, then a regular guest | Steam news |
| Simone | an aspiring software engineer (Women's Day 2024) | Steam news |
| Charlotte | the new face of Pizza Pass 4, apples (2025); nothing more found | Steam news |
| Jingles | a cat in sunglasses who plays the Christmas elf (074) | TV Tropes; Steam news |
| Oats; Pebble | a bunny (egg hunt, Pizza Pass 3); a sea otter (Pass 5) | Steam news |
| Alpine | winter 2026: a playful animal that collects trinkets; probably the ermine of 033 (guess) | Steam news |''')
e(F, r'''Counter room; kitchen; garden (4 beds); street front; from chapter 5 ZArena hall and artifact room, Cicero's restaurant, Keh-lifornia Pizza Kitchen, Alicante's stall. Event places: beach "the Wedge", castle, park with candy hunt, winter bus. Opposite the window stand in turn: Alicante's shop, ruin, convention hall, Big Data Pizza, ZArena.''',
     r'''| Place | Look and layout | What one does there |
|---|---|---|
| Counter room | one view into a room with a window wall: tables, counter with register and tip jar, the street and the rival's building behind (004 to 011; file 04, section 7) | takes orders, hands over, is paid |
| Kitchen | one long strip seen from above (016) | makes the pizza (file 01, section 2) |
| Garden, from chapter 4 | behind the shop: up to four beds of six squares, fence and street behind (028, 029, 082) | buys seeds, plants, waters, fertilises, harvests after about 12 hours; in chapter 5 two pieces of the stone tablet turn up by chance in the soil |
| Street front | roof, sign, awning, lamps, trees, pavement (079) | decoration only |
| ZArena main hall (chapter 5) | giant statue of Julius Cheeser, red carpet, Octavia's desk (024) | talks to Octavia; opens the diary on her desk with the code 5-6-4, counted from the plants |
| ZArena artifact room | exhibits, a broken display case, a cracked wall over the art, a helmet on a pedestal in the middle (as the guides tell it) | picks up a pizza cutter and two tablet pieces |
| Alicante's food stall | a stall in the park (027, 075) | after 300 figs: searches by clicking, finds zucchini seeds |
| Cicero's restaurant | stone oven, chequered cloths, cabinet of finds, family photos (025) | after 300 zucchini: finds a magazine article |
| Keh-lifornia Pizza Kitchen | cold lilac and orange, robot arm, test tubes, trophies, portraits of himself (026) | after 300 artichokes: finds a model of a pizza chain |
| Beach "the Wedge" (Bonfyre Fest) | a beach and your food truck | after the shop day, three guests a day with surfer orders |
| Dracula's castle (Halloween) | reached by bat teleport | cooks for his party (**not for ours:** vampire; clean: a costume party) |
| Doughland Park (Children's Day) | a park | hunts candy with the children |
| Winter | no place of its own found; a "North Pole Express" bus stands outside the window (033) | winter animals order at the counter |

Layouts of the event places beyond this: not found. Opposite the window stand in turn: Alicante's shop, ruin, convention hall, Big Data Pizza, ZArena.''')
e(F, r'''## 10. Events since 2020''', r'''## 10. Events since 2018''')
e(F, r'''13 events with goals of their own, 5 decoration sales and 3 early sales of kitchen sets (Halloween, autumn, winter).''',
     r'''13 events with goals of their own, 6 decoration sales (the last Carnival rerun is announced inside the Women's Day post) and 3 early sales of kitchen sets (Halloween, autumn, winter).''')
e(F, r'''| 14 more, each below 5% | not all readable on the Steam page; guides name Done And Dusted V, Diary Decoder, Expert Puzzle Solver, "Elementary, My Dear Ovenist!", Bear Buddy, Have a Heart, The Saucemaker, You Tried | |''',
     r'''| 14 more | not shown on the Steam page; listed below | not shown |''')
before(F, r'''On the tablet there are 300 more (Steam news, January 2025)''',
       r'''**The other 14** (names and tasks from a player's guide, Steam guide 3126312129, updated February 2025; its other 26 are the ones above):

| Name | Task |
|---|---|
| Bark Bark! | see the dog |
| Two Sides Balanced | help Pepertiti |
| Pizza Poet | help the poet |
| Student of Sauce | help the math student |
| The Saucemaker | help the daters (four orders for a date) |
| Social Network Star | a famous athlete shares your pizza (end of chapter 3) |
| Make it Special | make 25 House Specials |
| Don't You Guys Have TV? | switch the TV on |
| Lazy Day | make no pizza for a whole day |
| Do it myself | 10 days with no helper switched on |
| Diary Decoder | unlock Octavia's diary |
| Elementary, My Dear Ovenist! | find all clues |
| Expert Puzzle Solver | fix the stone tablet |
| Done And Dusted V | finish chapter 5 |

Bear Buddy, Have a Heart and You Tried belong to the old set (Steam news, 22 Dec 2023) and are not among the present 40.

''')
after(F, r'''- Content of chapter 6: not announced.''',
      r'''
- What the festival of day 4 is; more than a name or a line on Nikki and Lulu, Claire Cadenza and Charlotte; the layouts of the event places.''')

# ---------------------------------------------------------------- 03
F = "03-progression-and-economy.md"
e(F, r'''Players report 15 to 70 dollars a day in the first two chapters (P984, N107, N650)''',
     r'''Players report 5 to 70 dollars a day in the first two chapters (N650: about 5 at the start, about 70 by the end of chapter 1; N107: 30; P984: 15)''')
e(F, r'''in an older phone version bacon 14 and three ham pizzas 32.''',
     r'''in an older phone version bacon 14 and three ham pizzas 32 (picture in the OMG.rocks guide).''')
e(F, r'''| Helpers for sauce, cheese, cut and the 11 toppings of chapters 1 and 2 | 7,000 | 175 |''',
     r'''| Helpers for sauce, cheese, cut and the 12 toppings of chapters 1 and 2 (eggplant has one too: Steam discussions, 2023) | 7,500 | 188 |''')
e(F, r'''| Helpers for everything (24) | 12,000 | 300 at this pace, fewer later |''',
     r'''| Helpers for everything (24: three tools and 21 toppings) | 12,000 | 300 at this pace, fewer later |''')
before(F, r'''A player measured "2-3 hours in real life time to get to $500" (N300).''',
       r'''That every later topping has a helper is a guess: in early 2023 N119 found none for the new goods of chapter 4.

''')
e(F, r'''richest in ideas, but five price rises and 300 harvests |''',
     r'''richest in ideas, but five price rises and a garden that grows in real time |''')
e(F, r'''cooking becomes a side job; three gates of 300 harvests |''',
     r'''cooking becomes a side job; three gates of 300 garden pieces each (figs, zucchini, artichokes), a full bed of six plants for each |''')
e(F, r'''Seeds: basil 8 dollars for four, aubergine 4 each. One plant gives 50 units (60 after the 500-dollar improvement), so one harvest covers 2 to 3 full pizzas (calculation: 18 pieces each).''',
     r'''Seeds: basil 8 dollars for four, aubergine 4 each (picture 083). One plant gives 50 units (60 after the 500-dollar improvement; Gamer Journalist), so one harvest covers 2 to 3 full pizzas (calculation: 18 pieces each). The 300 pieces of each gate in chapter 5 are six plants, one full bed (calculation; there are no refined seeds for fig, zucchini or artichoke).''')
e(F, r'''7. Decoration is worth nothing in play (P689, P874), arcade cabinets earn nothing (P144).''',
     r'''7. Decoration does nothing that players can feel (P689, P874; a guide of 2023 says it brings better tips, NationHive: not checked), and arcade cabinets earn nothing (P144).''')

# ---------------------------------------------------------------- 04
F = "04-art-and-look.md"
e(F, r'''About 14 slots inside, 5 outside (roof, sign, awning, lamps, trees; 078, 079)''',
     r'''About 14 slots inside; outside the roof, sign, awning, lamps, trees and pavement things (078, 079)''')

# ---------------------------------------------------------------- 05
F = "05-story-and-characters.md"
after(F, r'''- **Kevin and Flora**, a couple with a proposal and wedding event. **(Romance: not for ours; clean: two old friends who open a shop together.)**''',
      r'''
- **People of the events** (Steve the surfer, Mayor Che, Allie and Valentina, Parker and Claire, Jingles, Oats and more): what is known stands in a table in `02-content.md`, section 7.''')

# ---------------------------------------------------------------- 07
F = "07-controls-and-interface.md"
e(F, r'''a week later the control update arrived.''',
     r'''a week later the control update arrived. It brought keyboard controls, hotkeys and key settings, not gamepad support (Steam news, 19 and 27 Nov 2024).''')
after(F, r'''The tablet on the counter opens all lasting systems as apps with one colour each: rating red, delivery yellow, quests violet, achievements blue, friends green (084).''',
      r'''

### Pause and the menu button
- **No pause button** stands on the screen: "there isnt a definitive pause button anywhere i can find" (P170, 2020).
- **The menu (three lines, top right)** is the way to pause. The studio wrote that "you can still pause by tapping on the top right button" and then the settings button (Steam discussions, 6 Nov 2019). A PC player found in March 2024 that Esc stops the clock while the guest's mood goes on falling, but that opening the menu stops both (Steam discussions, thread "Bug: Happy meter doesn't pause?"). Whether this has changed since is not known.
- **Other tries:** P170 got a kind of pause with the achievement screen, the menu or the Home button; after a wrong click the game ran on and the guest left.
- **Reading does not stop the clock:** order slip (N128), recipe book (N697).
- **The settings screen holds** (replies in Steam discussions, 2023 to 2026): language, sound, a graphics switch "HQ" (N806 calls it HD; a change needs a restart), the keyboard settings (pressing that button also syncs the Steam achievements), a headset button "Help/Support" and the TapBlaze ID.
- **Menu keys, not confirmed:** a search summary of a fan wiki's hotkey list (the wiki was not read) names F1 for a pause menu and F2 for the settings.
- What else the menu holds: not found (no picture or guide read shows it open).''')
e(F, r'''The same menu can be opened by day through the menu button.''',
     r'''The same shop can be opened by day (091, a phone picture with a back arrow); that one reaches it through the menu button is a guess.''')
e(F, r'''| News | tells which topping will be wanted | easily skipped |''',
     r'''| News | tells which topping will be wanted | easily skipped (it has a skip button, 098) |''')
e(F, r'''- News, talk and repeated scenes can be skipped or sped up by clicking (since April 2019).''',
     r'''- The news has a skip button (098), and a click hurries the guests' talk (Steam news, 3 April 2019). Whether repeated scenes can be skipped was not found.''')
after(F, r'''sentences about watching adverts (N252, N347, P544).''',
      r'''
9. **No pause button** (section 2): one has to go through the menu, and a wrong click leaves the guest waiting (P170).''')

# ---------------------------------------------------------------- 08
F = "08-what-players-liked.md"
e(F, r'''**Voices:** "I am the manager of a pizzeria. After a 12-hour shift I come home and start this game. I hate people." (P775, 38 helpful, translated from Russian).''',
     r'''**Voices:** "After a 12-hour shift I come home and start this game. I hate people." (P775, a pizzeria manager, 38 helpful, translated from Russian).''')
e(F, r'''- **How often:** read about 50 name the Papa's games, Club Penguin or flash games.
- **Voices:** "there is almost a childhood nostalgia to this game" (P609).''',
     r'''- **How often:** read about 50 name the Papa's games, Club Penguin or flash games.
- **Why:** many played those browser games as children and find the same job again, with a story and more in it: "It's everything I wanted from Papa's Pizzaria, and more." (P795, 10 helpful).
- **Voices:** "there is almost a childhood nostalgia to this game" (P609). "brings me the same joy that the Papa Louie games gave me as a child" (P581).''')
e(F, r'''- **How often:** count 24, read about 60, in every language.''',
     r'''- **What:** the pizza on the screen makes players want a real one.
- **How often:** count 24, read about 60, in every language.
- **Why:** the food is drawn big and warm, and the player builds it piece by piece and watches it come out of the oven (guess; reviews report the craving more often than its cause).''')

# ---------------------------------------------------------------- 09
F = "09-what-players-disliked.md"
e(F, r'''one helper 500; each topping about 100; repairs in between.''',
     r'''one helper 500; a topping 20 to 125 where the price is known (file 02); repairs in between.''')
e(F, r'''- **How often:** count 83, read about 70.''',
     r'''- **How often:** count 83, read about 70.
- **Reason:** the players have paid, and the fault stops the game, often at the garden that chapter 4 needs (N760, N771, N792), while new content to pay for keeps coming: "The devs keep churning out content that you need to pay for, but without a way to actually play the game" (N762).''')
e(F, r'''- **How often:** count 65, read about 50.''',
     r'''- **How often:** count 65, read about 50.
- **Reason:** achievements are the last goal of the most loyal players; the rework took back what they had earned, and the 200 new ones asked for years of play (500 days of logging in, N456).''')
e(F, r'''detective visits one per day; chapter 4 asks for 300 harvests, chapter 5 for 900.''',
     r'''detective visits one per day; chapter 5 asks three times for 300 pieces from the garden (figs, then zucchini, then artichokes: six plants each time).''')
e(F, r'''- **What:** little cooking, 3 x 300 harvests, a hidden lockpick, stone pieces that appear by chance.''',
     r'''- **What:** little cooking, three waits for 300 garden pieces, a hidden lockpick, stone pieces that appear by chance.''')
e(F, r'''- **How often:** read about 20, mostly players with 40 to 150 hours.''',
     r'''- **How often:** read about 20, mostly players with 40 to 150 hours.
- **Reason:** who comes this far wants story and cooking and gets waiting and steps that need a guide, so "it felt like a chore" (N610).''')
e(F, r'''- **How often:** read about 26 for the window, about 15 for panning and bin.''',
     r'''- **How often:** read about 26 for the window, about 15 for panning and bin.
- **Reason:** players see the phone's layout put on a monitor without rework: "a pure mobile game that was slapped onto the PC without any love or adaptation" (N806, translated from German).''')
e(F, r'''- **What:** decoration has no effect; tables stood empty for eight years; machines earn nothing; only one guest at a time.''',
     r'''- **What:** decoration does nothing that players can feel; tables stood empty for eight years; machines earn nothing; only one guest at a time. (A guide of 2023 says decoration brings better tips (NationHive), and guides of that year name hidden guests who came for tables or a jukebox, file 02, section 7, who seem to be gone, P888.)''')
e(F, r'''- **How often:** read about 25 in both groups.''',
     r'''- **How often:** read about 25 in both groups.
- **Reason:** players expect bought things to change something: decorations "could have raised the money earned, or drawn in customers" (P874, translated from Turkish), and late on the game turns into daily quests driven by decoration (P1008).''')
e(F, r'''- **How often:** read about 15, but strong in German, Russian, Turkish, Polish and Chinese.''',
     r'''- **How often:** read about 15, but strong in German, Russian, Turkish, Polish and Chinese.
- **Reason:** the order is the whole game, so a wrong word means a wrong pizza and the money back, and word games do not survive translation.
- **Voices:** "the Turkish translation is worse than Google Translate" (N426, translated from Turkish). "Because of mistakes in the Turkish translation we lose money for nothing" (N76, translated).''')
e(F, r'''- **How often:** read about 12, among them two of the most helpful reviews of all (P698 with 171, N167 with 82).''',
     r'''- **How often:** read about 12, among them two of the most helpful reviews of all (P698 with 171, N167 with 82).
- **Reason:** the day is timed, the handwork fine and long, and no setting eases either; the one calm mode, Zen Mode, opens on day 22, out of reach for some (N151).''')
e(F, r'''The press of 2020 tested the Switch version without paid extras. Therefore the two loudest player complaints (1 and 2) do not appear there at all.''',
     r'''The press of 2020 tested the Switch version, which has no paid extras: complaint 1 does not appear there, and Gaming Route even finds that everything can be earned "without too much of a grind". Complaint 2 appears once: Gaming Route holds that the game is probably better played on a phone, "Especially considering it's free there without any egregious microtransactions".''')

# ---------------------------------------------------------------- 11
F = "11-how-ours-could-be-better.md"
e(F, r'''| 300 and 900 harvests, clues that appear by chance | 09-12 |''',
     r'''| three waits for 300 garden pieces each, clues that appear by chance | 09-11, 09-12 |''')
e(F, r'''no guests popping up from under the counter,''',
     r'''no guests rising from below the counter (as GPGP's seem to; guess),''')
e(F, r'''Pause at any moment and go on at the same second.''',
     r'''Pause at any moment and go on at the same second (GPGP has no pause button: one goes through the menu, and in 2024 Esc stopped the clock but not the guest's mood, file 07).''')

# ---------------------------------------------------------------- 12
F = "12-sources.md"
after(F, r'''| https://steamcommunity.com/sharedfiles/filedetails/?id=2407105992 | a player's collection of order lines with the right pizza (main story, to chapter 5) |''',
      r'''
| https://steamcommunity.com/sharedfiles/filedetails/?id=3126312129 | a player's achievement guide (40 of 40, updated 8 Feb 2025): names and tasks, among them the 14 the Steam page does not show |
| https://steamcommunity.com/app/770810/discussions/0/4309452818504147547/ | thread "Bug: Happy meter doesn't pause?" (2024): how pausing behaves |
| https://steamcommunity.com/app/770810/discussions/search/?q=pause (also `?q=settings+button` and `?q=eggplant`) | the studio's answer on pausing (Bug Report Thread, 6 Nov 2019), what the settings screen holds, the eggplant helper (June 2023) |''')
e(F, r'''| https://gamerjournalist.com/use-these-upgrades-if-you-want-your-pizza-shop-to-stand-out/ | upgrades and prices |''',
     r'''| https://gamerjournalist.com/use-these-upgrades-if-you-want-your-pizza-shop-to-stand-out/ | upgrades and prices, refined seeds and how they are unlocked |''')
after(F, r'''| The agent's name | Nasir Amin | Nasim Amin (TV Tropes, one guide) |''',
      r'''
| A guest at zero happiness | leaves (P170, 2020; N40, 2021) | can still be served for cents (N697, 2026); a guest you cannot serve does not leave (P390, 2021) |
| Sending a guest away | announcements: a reject feature (2022), Reject Tickets (2023) | players: one cannot refuse (N91, 2022; N300, 2024) |
| Chapter 1 toppings on sale | from night 1 (Switch picture 090) | after days 3, 5, 8 and 11 (Showgamer, 2025) |
| What decoration does | nothing (P689, P874) | better tips (NationHive, 2023) |''')
e(F, r'''- Names and shares of 14 of the 40 Steam achievements (only those the guides name).''',
     r'''- Shares of the 14 achievements the Steam page does not show (names and tasks come from a player's guide).
- What happens at zero happiness in the present version; what the festival of day 4 is; what the menu holds besides settings; the layouts of the event places; more about Nikki and Lulu, Claire Cadenza and Charlotte (guides, TV Tropes, announcements, reviews; the fan wiki refuses programs).''')
after(F, r'''Later pages were reached by their addresses only; the limit was not worked around.''',
      r''' (The later repair used four searches.)''')

# ---------------------------------------------------------------- pictures
for F in ("images/index.md", "_work/keep.txt"):
    e(F, r'''Five slots outside: roof, sign, awning, lamps, trees and pavement things.''',
         r'''Slots outside: roof, sign, awning, lamps, trees and pavement things.''')

# ---------------------------------------------------------------- apply
texts = {}
bad = []
for f, old, new in EDITS:
    if f not in texts:
        texts[f] = io.open(ROOT + f, encoding="utf-8", newline="").read()
    n = texts[f].count(old)
    if n != 1:
        bad.append((f, n, old[:90]))
        continue
    texts[f] = texts[f].replace(old, new)
for f, t in texts.items():
    io.open(ROOT + f, "w", encoding="utf-8", newline="").write(t)
print("applied", len(EDITS) - len(bad), "of", len(EDITS))
for f, n, o in bad:
    print("NOT APPLIED", f, n, o.encode("ascii", "replace").decode())
