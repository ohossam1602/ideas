import io

E = []  # (file, old, new)
def e(f, old, new):
    E.append((f, old, new))

# ---------- 00 ----------
f = '00-overview.md'
e(f, r'''| Players | 1. Playing together has been announced since 2024 and was "worked on" in November 2025, not released | Steam news, 2025-11-11 |''',
     r'''| Players | 1. Playing together was hoped for since 2024 (the makers then: not against adding it if the game succeeds, translated); on 2025-11-11 they announced that they were working on it; not released | CzechCrunch, 2024-02-08; Steam news, 2025-11-11 |''')
e(f, r'''| Length | Coffee World about 3 hours, all three worlds about 9 to 11 hours; every achievement 5 to 15 hours | Bonus Action, 2026-04-25; reviews P1141, P308, P1204 |''',
     r'''| Length | Coffee World about 3 hours and all three worlds about 9 to 11 (Bonus Action: its writer's own time and estimate); every achievement from 5 hours (P1141) through 8 to 15 (P79, P937, P308) to over 20 when there were only two worlds (P189) | Bonus Action, 2026-04-25; reviews |''')
e(f, r'''Better quality needs 2, then 4, then 6 recipes |''',
     r'''The Extreme Day needs at least 2, then 4, then 6 recipes in the menu (P937) |''')
e(f, r'''| **The whole game** (9 to 11 hours) |''',
     r'''| **The whole game** (about 9 to 11 hours, Bonus Action's estimate) |''')
e(f, r'''| At the same time now | About 20 | SteamSpy, 2026-12-25 |''',
     r'''| Most at the same time on the day before | 20 | SteamSpy ("Peak concurrent players yesterday"), 2026-12-25 |''')
e(f, r'''| Best and worst months | 95% in November 2024 (293 reviews), 75% in March 2026 (only 12 reviews) | Review history, Steam, 2026-12-25 |''',
     r'''| Best and worst months | Best of the three months with more than 100 reviews: November 2024, 95% of 293. Six small months reach 100% (the largest: June 2026, 26 of 26). Worst: March 2026, 75% of only 12 | Review history, Steam, 2026-12-25 |''')

# ---------- 01 ----------
f = '01-gameplay.md'
e(f, r'''Needs a minimum of 2 recipes (map S), 4 (map M), 6 (map L) in the menu |''',
     r'''Needs a minimum of 2 recipes (map S), 4 (map M), 6 (map L) in the menu (P937; the map screen shows 2 in `018-map-extreme-day-two-recipes.jpg` and 6 in `019-map-extreme-day-six-recipes.jpg`) |''')
e(f, r'''Later no: customer days always pay more than a treasure, so experienced players take the way with most guests (P365, 09-9).''',
     r'''Later no: experienced players find that a customer day always pays more than a treasure, so they take the way with most guests (P365, 09-9).''')
e(f, r'''**Calling guests:** a bell lets the next guest come earlier (N105). There is no reward for it (P1105).''',
     r'''**Calling guests: the Customer Bell.** An object that is bought and stands in the world like a machine: a bell hanging from a wooden post. A teal one stands beside the fountain in `053-tea-long-queue-from-above.jpg`, a blue one in the title scene behind the window in `071-save-slots-and-weekly-challenge.jpg` (our reading of the pictures). Its price was not found; the shop guide of 2024-12-27 does not list it.
- **Effect:** the makers write that it "lets you call in more customers instantly and helps fill the line quickly" (Steam discussion, 2025-06-08). Nothing extra is paid for calling early (P1105).
- **Uses:** to shorten slow days (N105); to save time in the weekly challenge, where the makers name it too (2025-09-25); to fill the queue for the achievement Still Standstill.
- **Limit and risk:** no limit was found; a comment under the achievement guide says "you can just spam the bell". A player warns that ringing too often, mainly late in a challenge, makes the line so long that a guest runs out of patience (Steam discussion, 2026-02-05).
- **Key or button that rings it: not found** (patch notes, store page, guides, forum, press, reviews). Guess: the key for taking things, while facing the bell.''')
e(f, r'''The order most players recommend: automatic grinder first, then second table and more cups, then dishwasher, then a second machine for the drink sold most (Famitsu, 2026-07-25; Game*Spark, 2024-05-29). Game*Spark's reporter nearly cried with joy when the dishwasher took several cups at once.''',
     r'''**What to buy first:** no source gives a full order. Famitsu (2026-07-25) advises buying the automatic version of a grinder you use often, stopping at shops regularly to improve the equipment and, in the Tea World, getting a large kettle. Game*Spark's reporter (2024-05-29) had the impression that appliances and upgrades help more than new recipes, and nearly cried with joy when the dishwasher took several cups at once. One Korean player's tip is to put out two tables (P1112).''')
e(f, r'''Many learn late that the order cards at the top exist (P308), what "5 servings" means (P1077), that the restart can be switched off, or that a new world needs a new save (P934).''',
     r'''Single players report learning late that the order cards at the top exist (P308), what "5 servings" means (P1077) or that a new world needs a new save (P934). The Customer Bell is not explained either: "I didn't even know it has any effect; it's not described in the store." (a player, Steam discussion, 2026-01-03).''')

# ---------- 02 ----------
f = '02-content.md'
e(f, r'''| Devices | 53, plus 12 sets of dishes | Yes, one price missing |''',
     r'''| Devices | 54 (53 in the shop guide and the Customer Bell), plus 12 sets of dishes | Yes, two prices missing |''')
e(f, r'''| Lasting road effects | 9 symbols seen on pictures, one more reported | Not certain that these are all |''',
     r'''| Lasting road effects | 9 symbols seen on pictures | Not certain that these are all |''')
e(f, r'''Extreme Day, at least 2 recipes | First machines''', r'''Extreme Day, at least 2 recipes (`018`, P937) | First machines''')
e(f, r'''Extreme Day, at least 4 recipes | Larger square''', r'''Extreme Day, at least 4 recipes (P937) | Larger square''')
e(f, r'''Extreme Day, at least 6 recipes | Largest square''', r'''Extreme Day, at least 6 recipes (`019`, P937) | Largest square''')
e(f, '| not seen | Guests pay less, \u221210%, in the words of one player | N63 |',
     '| no symbol of its own (guess) | A player writes that "lazier customers reduces your profit by 10%", probably meaning the "Customers \u221210%" effect above | N63 |')
e(f, r'''| Trash Bin | 20 | | | endless |''',
     r'''| Trash Bin | 20 | | | endless |
| Customer Bell | not found | rung by the player (key not found) | | calls guests in early (`053`; see 01, section 5) |''')
e(f, r'''| Still Standstill | 5.0% | Eight guests waiting in line |''',
     r'''| Still Standstill | 5.0% | Eight guests waiting in line (the makers advise one table and the Customer Bell, Steam discussion, 2025-06-08) |''')
e(f, r'''- Prices of Catchy Ad, Giant Ice Cream Cone, Pinwheels and popsicle freezer; coins per cup''',
     r'''- Prices of Catchy Ad, Giant Ice Cream Cone, Pinwheels, popsicle freezer and Customer Bell; the key that rings the bell; coins per cup''')
e(f, r'''Looked in: Steam store, news, achievements, reviews and guides,''',
     r'''Looked in: Steam store, news, achievements, reviews, guides and discussions,''')

# ---------- 03 ----------
f = '03-progression-and-economy.md'
e(f, r'''| Map 2 won | Extreme Day with at least 4 recipes |''', r'''| Map 2 won | Extreme Day with at least 4 recipes (P937) |''')
e(f, '**Formula seen in the setup window:** number of guests today \u00d7 price of the drink ordered \u00d7 multiplier of caf\u00e9 quality \u00d7 effects of the road.',
     '**What the recipe window shows** (`027-select-recipes-cafe-quality.jpg`): the stars of caf\u00e9 quality, "Today" with the number of guests and a coin multiplier (for example 7 guests, 1.29x), and the sentence "Select more recipes or recipes with higher quality to increase the quality of your caf\u00e9." No window, page or review states a formula. **Guess:** a day brings about the cup prices below times that multiplier, more with a "Customers pay +10%" effect; effects on guest numbers change only how many order.')
e(f, r'''Treasure stops give one of three gifts, for example 45 coins. That is less than almost any working day, which is why experienced players avoid them (P365).''',
     r'''Treasure stops give one of three gifts, for example 45 coins (`020-treasure-choice-of-three.jpg`). That is more than a first day with five guests (about 30) but far less than a late one (about 450). P365, who played much PlateUp!, holds that a customer round always brings more and that treasures are never worth it.''')
e(f, r'''plain devices 50 to 120, large, turbo and automatic ones 90 to 240, decorations 40 to 180.''',
     r'''plain devices 40 to 120 (a second pot 30), large, turbo and automatic ones 90 to 260, the Ice Cream Stand 250, decorations 40 to 180.''')
e(f, r'''(Steam guide on the shop, 2024-12-27, and shop pictures). The full list is in 02.''',
     r'''(Steam guide on the shop, 2024-12-27, and shop pictures). The full list is in 02; the price of the Customer Bell was not found.''')
e(f, r'''| All achievements | 5 to 15 hours in all | | P1141, P79, P1204, P308 |''',
     r'''| All achievements | 5 to over 20 hours in all | | P1141, P79, P1204, P308, P189 |''')

# ---------- 07 ----------
f = '07-controls-and-interface.md'
e(f, r'''| Aim without walking | not found |''',
     r'''| Ring the Customer Bell | not found | not found | A bought object standing in the world (`053-tea-long-queue-from-above.jpg`); no button for it is on the day screen in our pictures; see 01, section 5 |
| Aim without walking | not found |''')
e(f, r'''| Camera | Focus: whole scene or other choices | same |''',
     r'''| Camera | "Camera focus", set to full scene in the picture; the other choices were not found | same |''')

# ---------- 08 ----------
f = '08-what-players-liked.md'
e(f, r'''all 23 achievements in about 5 to 15 hours, none of them unfair''',
     r'''all 23 achievements in about 5 to 15 hours (over 20 for one early player, P189), none of them unfair''')
e(f, r'''| Gaming Professors, Czech Republic (2026-02-08) | 8.5/10 (score from OpenCritic) | Text not readable for us (site refused) |''',
     r'''| Gaming Professors, Czech Republic (2026-02-08) | 8.5/10 (score from OpenCritic) | A cosy look "with surprisingly challenging gameplay" (from the one passage OpenCritic quotes; full text not read, site refused) |''')
e(f, r'''| SomHráč, Slovakia (2024-06-02) | 70% (score from OpenCritic) | Text not readable for us (server error) |''',
     r'''| SomHráč, Slovakia (2024-06-02) | 70% (score from OpenCritic) | For people who like simple roguelites "a good addition to the genre" (the sentence OpenCritic quotes; full text not read, server error) |''')
e(f, r'''**Press and players agree** on look, music, mild failure and the good fit for one player. **They differ** on the map:''',
     r'''**Press and players agree** on look, music and the good fit for one player. **On failure** they part: the press calls it mild (LadiesGamers, Gaming.net), while players are split, about 47 liking that upgrades stay (08-9) and about 70 disliking being sent back (09-5). **They differ** too on the map:''')

# ---------- 09 ----------
f = '09-what-players-disliked.md'
e(f, r'''All of it is seen after about 3 to 15 hours.''', r'''All of it is seen after about 3 to 15 hours (over 20 for one early player, P189).''')
e(f, r'''Guests arrive singly, with fixed gaps; a bell calls the next one early but brings nothing.''',
     r'''Guests arrive singly, with fixed gaps; the Customer Bell, bought in the shop, calls them in early but brings nothing extra (P1105; see 01, section 5).''')
e(f, r'''the machines and decorations add up for ever, while the days do not grow with them. Update 1.1 made the normal level milder (2024-05-29), and a fuller menu lowers the number of guests, so more work leads to less rush.''',
     r'''the machines and decorations add up for ever, while the days do not grow with them, and a fuller menu lowers the number of guests, so more work leads to less rush. Two players also feel that an update made the game easier (N43, August 2024; P728, November 2024, who says the difficulty was lowered and the restart is no longer forced). No patch note says that Normal became easier: 1.1 added the Cozy and Hard levels, the restart switch and other options (Steam news, 2024-05-29), and a week later P336 still called the default a bit tense.''')
e(f, r'''since 2024-05-29 a box in the difficulty window switches the restart off. Many never find it; a player who rated the game 6.5/10 says there is only "a super hard mode where you have to start over, or a super easy mode where you can keep going no matter what" (P853).''',
     r'''since 2024-05-29 a box in the difficulty window switches the restart off. For some this is all or nothing: a player who rated the game 6.5/10 knows "a super hard mode where you have to start over, or a super easy mode where you can keep going no matter what" and would like "some sort of medium" (P853). Some later reviews complain of the restart without naming the switch (N55, N68, N93).''')
e(f, r'''customer days always pay more than a treasure, so the best way is always the one with most customer days.''',
     r'''experienced players find that customer days always pay more than a treasure, so the best way is the one with most customer days.''')
e(f, r'''the idea comes from a card game in which each step changes your cards. Here nothing on the way changes how you work.''',
     r'''the map looks like that of the card game Slay the Spire (players see the likeness, P120, P340; the makers did not name it), where each step changes your cards. Here nothing on the way changes how you work.''')
e(f, r'''| 2024-11 | 95% of 293 | Ice Cream World and a sale: the best month |''',
     r'''| 2024-11 | 95% of 293 | Ice Cream World and a sale: the best of the busy months (over 100 reviews) |''')
e(f, r'''For some early players update 1.1 went too far: "the devs have stripped the game back and made it child's play" (N43).''',
     r'''One early player feels that an update went too far: "the devs have stripped the game back and made it child's play" (N43, 2024-08-20; the review names no version).''')
e(f, r'''leads to accidents because the hands still make the old one |''',
     r'''leads to accidents because the hands still make the old one; starting over after one angry guest made for harsh days (translated) |''')
e(f, r'''Both criticise restart, hold buttons and swapping.''',
     r'''Both criticise hold buttons and swapping. On the restart they part: LadiesGamers and Gaming.net call failure mild (Game*Spark's reporter did speak of harsh days), while players are split: about 47 like that upgrades stay (08-9) and about 70 dislike being sent back, 21 of them among the 108 negative reviews (09-5).''')

# ---------- 10 ----------
f = '10-similar-games.md'
e(f, r'''| 97% of 77,896 English | Source of the branching map |''', r'''| 97% of 77,896 English | Branching map of the same kind |''')
e(f, r'''2022-08-04, about the same price as Coffee Caravan. You choose''',
     r'''2022-08-04. Full price 19.99 USD, about two thirds more than Coffee Caravan's 11.99; in the sales running on 2026-12-25 the two were close, 4.99 and 5.99 USD (Steam). You choose''')
e(f, r'''The branching map of Coffee Caravan comes from here.''',
     r'''The branching map of Coffee Caravan is of the same kind: LadiesGamers and players (P120, P340) see this game in it. Its makers did not name it; the models they named are PlateUp!, Overcooked, Unrailed "and a few others" (translated; CzechCrunch, 2024-02-08).''')

# ---------- 11 ----------
f = '11-how-ours-could-be-better.md'
e(f, r'''- **Hidden switches.** The switch against the restart existed, and many never found it (09-5).''',
     r'''- **All-or-nothing mercy.** The restart can only be on or off, and a player asked for something in between (09-5, P853). Improvement 1 is that middle way.''')

# ---------- 12 ----------
f = '12-sources.md'
e(f, r'''the condition of every achievement | 02 |''',
     r'''the condition of every achievement; one comment on the Customer Bell | 01, 02 |
| https://steamcommunity.com/app/2649080/discussions/search/?q=bell | Five posts on the bell, which led to the two threads below | 01 |
| https://steamcommunity.com/app/2649080/discussions/0/595151065797644737/ | The makers (2025-06-08) on the Customer Bell and the achievement Still Standstill | 01, 02 |
| https://steamcommunity.com/app/2649080/discussions/0/596286289747381349/ | Weekly challenge thread (2025-09 to 2026-02): the makers name the bell; two players on what it does | 01 |''')
e(f, r'''| https://opencritic.com/game/16739/-/reviews | Three critics with scores |''',
     r'''| https://opencritic.com/game/16739/-/reviews | Three critics with scores and a passage of each |''')
e(f, r'''Text of the Czech review; only the score is known |''', r'''Text of the Czech review; only the score and the passage on OpenCritic |''')
e(f, r'''Text of the Slovak review; only the score |''', r'''Text of the Slovak review; only the score and the sentence on OpenCritic |''')
e(f, r'''?id=3251703717 (Russian) and https://steamcommunity.com/app/2649080/discussions/ | Not opened: the limit of two Steam community guides or discussions was used up |''',
     r'''?id=3251703717 (Russian) and the other discussion threads | Not opened: the limit of two Steam community guides or discussions for each teammate |''')

# ---------- images/index ----------
f = 'images/index.md'
e(f, r'''camera far back, whole blossom tree visible |''',
     r'''camera far back, whole blossom tree visible; a teal bell on a post (the Customer Bell) stands beside the fountain |''')
e(f, r'''a number beside a bar symbol and the buttons Play and Results |''',
     r'''a number beside a bar symbol and the buttons Play and Results; in the title scene at the right a blue bell on a wooden post |''')

# ---------- apply ----------
files = {}
bad = []
for f, old, new in E:
    if f not in files:
        files[f] = io.open(f, encoding='utf-8', newline='').read()
    n = files[f].count(old)
    if n != 1:
        bad.append((f, n, old[:90]))
        continue
    nl = '\r\n' if '\r\n' in files[f] else '\n'
    files[f] = files[f].replace(old, new.replace('\n', nl))
for f, t in files.items():
    io.open(f, 'w', encoding='utf-8', newline='').write(t)
print(len(E), 'edits,', len(bad), 'not applied')
for b in bad:
    print('  MISS', b)
