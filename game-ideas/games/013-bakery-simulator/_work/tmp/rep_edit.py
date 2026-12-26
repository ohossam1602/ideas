# -*- coding: utf-8 -*-
# Repair of the gaps listed in checks/013-1.md. All edits are checked first, then written together.
import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
BASE = "D:/Omar Games/games/013-bakery-simulator/"
files, errors, log = {}, [], []


def load(f):
    if f not in files:
        with open(BASE + f, encoding="utf-8", newline="") as h:
            files[f] = h.read().replace("\r\n", "\n")
    return files[f]


def sub(f, old, new):
    t = load(f)
    n = t.count(old)
    if n != 1:
        errors.append("%s: %d x %r" % (f, n, old[:80]))
        return
    log.append((f, "SUB", old, new))
    files[f] = t.replace(old, new)


def line(f, start, new):
    t = load(f)
    L = t.split("\n")
    hit = [i for i, x in enumerate(L) if x.startswith(start)]
    if len(hit) != 1:
        errors.append("%s: %d lines start with %r" % (f, len(hit), start[:80]))
        return
    log.append((f, "LINE", L[hit[0]], new))
    L[hit[0]] = new
    files[f] = "\n".join(L)


F = "00-overview.md"
line(F, "- Average play time of all owners", "- Average play time of all owners 5 hours 6 minutes, middle value 4 hours 15 minutes (SteamSpy, read 2026-12-25; the page is under data recovery and marks its owner data as out of date, so this may be old too: guess).")
line(F, "| 2 Dec 2026 |", "| 2 Dec 2026 | 100,000 to 200,000 owners on Steam (includes bundles); SteamSpy marks this as out of date | SteamSpy, read 2026-12-25 |")
sub(F, "| Jul 2019 | Planned for PC in October 2019 and consoles in 2020 (Bakery and Snacks, 2019-07-30) |\n| Jun 2019 to Mar 2022 | 97 public work diaries on Steam (Steam posts) |\n",
       "| Jun 2019 to Mar 2022 | 97 public work diaries on Steam (Steam posts) |\n| Jul 2019 | Planned for PC in October 2019 and consoles in 2020 (Bakery and Snacks, 2019-07-30) |\n")
line(F, "| 4 May 2022 |", "| 4 May 2022 | The publisher Gaming Factory says sorry \"for not listening to your feedback before the premiere\" (Steam post) |")
line(F, "Promised in the diaries or in the press and never made:", "\n".join([
    "Promised or announced and never made:",
    "",
    "- People in the world, and a story mode with extra jobs: to both wishes the studio answered that they will come (its forum thread \"Suggestions & ideas\", 22 June 2020, translated from Polish). The same answer says that drivers, among others, could be hired; of staff only the courier came.",
    "- Choosing a place to rent for the bakery, free baking experiments, rival bakeries that open and go broke, special orders with bread sculptures, a fermentation chamber, loading the truck by hand (early announcements in the press: Game*Spark, 2019-02-13; Bakery and Snacks, 2019-07-17; Gamepressure).",
    "- Cookies and cakes \"soon\" (Steam diary no. 5, 2019-07-24): muffins and brownies came, cookies and decorated cakes did not.",
    "",
    "Only asked about or floated as ideas, never promised: own bakery shops (diary no. 27), large refrigerators or warehouses (diary no. 1), repairs, cleaning and rats (diary no. 32; in June 2020 the studio wrote that it was thinking about repairs).",
]))

F = "01-gameplay.md"
line(F, "- The real goals are the tracks:", "- The real goals are the tracks: level 30, six clients with nine good orders each (what makes an order good: see \"Clients\"), three bakeries, every recipe, machine and style.")
line(F, "| Weigh |", "| Weigh | Carry a bowl to the rack, choose a scoop (1, 5, 20, 50, 100 or 500 g; N330) with Q, E or the mouse wheel, click or hold on each jar | Flour silo and liquid station with keypad, later exact amounts by Wi-Fi | Too much of one thing. Take back all or part of it: choose a size and right click (see \"Taking things back\") |")
line(F, "| Shape | One small puzzle", "| Shape | One small puzzle per piece; buns and breads share one (the ring), baguette, croissant, bagel and pretzel have their own | Bread rounder, bun press, baguette machine (which costs score, see \"Quality and score\"). Bagels and pretzels stay hand work, though the divider can cut bagel dough (guide G1) | Wrong shape chosen; still paid, but less (P639) |")
line(F, "Order matters less than in a real bakery:", "Order matters less than in a real bakery: ingredients may go in in any sequence, all at once. There is no resting time for the dough. Among those who miss it are a working baker (P8, 80 helpful votes) and P119, both of whom call it the most important part; others are glad that nobody has to wait (P86, P520).")
line(F, "| Croissant | Cut,", "| Croissant | Cut, roll the dough flat by moving the mouse up and down, cut triangles, roll up | About 15 seconds each by hand (P87); \"My arm legitimately got tired\" (N63). First orders are for 64 to 75 pieces. The baguette machine rolls croissants too; N63 learned that only afterwards |")
line(F, "- Small faults in weight cost only a little (N18).", "- Small faults in weight cost only a little (N18).\n- A machine can cost quality: the baguette machine (baguettes and croissants) takes about 15 to 30 percent off, depending on the item and the perks earned (guide G3, June 2022). The game gives no reason; players remark on the low score, ask why or count it among the faults (P122 in May 2022, P297 in August 2022, N223 in September 2023).")
sub(F, "The good spice pays about one and a half times as much (P1183).", "One player reckons that it pays about one and a half times as much (P1183, an estimate).")
line(F, "- \"Pluck\": take back the last ingredient.", "- \"Pluck\": take back what was added last. Loading tip: \"Pluck is a really useful tool in your inventory! It removes the last added ingredient from the bowl.\" (`073-doughnut-diner-and-brownies.jpg`; also Steam diary no. 70). It does not work on eggs (Cat with Monocle, 2024-05-17) or in the big trolley bowl (N518).\n- Part of an amount: at the rack pick a size (Q, E or mouse wheel) and right click before going on to the next ingredient; that takes back just as much as the size holds (guide G3; N647 names the right click). Guide G3's trick: \"To get 99 ml of yeast, I add 100 then remove 1\". That this right click is the \"Pluck\" of the loading tip is a guess.")
line(F, "- Every third good order for a client gives a perk", "- Every third good order for a client gives a perk that works for the whole business (list in 02-content.md). An order counts as good when its satisfaction score is high enough; the score looks at completeness, recipe quality and time (guide G3). The score that is needed was not found.")
sub(F, "Perks lower price and tip to 3 and then 2 percent each (guide G1).", "Perks lower price and tip to 3 and then 2 percent each (guide G1). No guide or patch note says what a failed trip does to the order: one player says it arrives late and the pay is cut (N646), another that it does not arrive at all (P519, translated).")
sub(F, "call the client for more time (once a day, only before you are late).", "call the client for more time (a perk of 5 Min Bakery: once a day, only before you are late, and at a money penalty; tooltip in `050-book-after-first-day.jpg`, ZdobywcyGier.eu, 2024-04-02).")
sub(F, "Not possible. About 16 good reviews ask for two players.", "Not possible. About 12 good reviews ask for playing together (word search in many languages, hits read).")
line(F, "- The tutorial can be skipped with Esc", "- The tutorial can be skipped with Esc (Steam post, 2022-07-04), but then it can never be played again (N232).\n- The patch of 13 May 2022 made the steps with Pluck and the bin clearer, and since then the lesson notices a wrong ingredient in the bowl from 1 g on, before from 5 g (patch note).")

F = "02-content.md"
line(F, "Not in the game although it was planned:", "Not in the game although it was announced: choosing a place to rent for the bakery, and a fermentation chamber among the first equipment (Gamepressure). About own bakery shops (diary no. 27) and large refrigerators or warehouses (diary no. 1) the studio only asked; neither was promised.")
sub(F, "Nothing goes bad and butter needs no fridge (guide G3).", "Butter, yoghurt, milk and eggs stand on the rack without a fridge (guide G3); nothing was found about anything going bad.")
line(F, "| Baguette machine |", "| Baguette machine | 500 | Rolls baguettes and also croissants, which the game never says. Its goods score about 15 to 30 percent lower, by item and perks, and the game gives no reason (guide G3) | Wheels from level 29, 200: can be moved to the divider |")
sub(F, "Being able to run is locked behind the sixth order of a client.", "The limit and the price of the delay call come from the tooltip in `050-book-after-first-day.jpg` and from ZdobywcyGier.eu (2024-04-02).\n\nBeing able to run is locked behind the sixth order of a client.")
line(F, "| Ingredient rack |", "| Ingredient rack | start | Jars and bottles | Commercial from level 8, 250: holds more; industrial from level 24, 750: holds the most (guide G1). Guide G3 says an upgraded rack also orders low items by itself; G1 gives self-ordering only to silo and liquid station |")
line(F, "| Pluck |", "| Pluck | Takes back the last ingredient; at the rack a right click takes back as much of it as the chosen scoop size holds (guide G3; that this is Pluck's button is a guess) |")
sub(F, "Each client has nine steps; steps 3, 6 and 9 give something for the whole business (guide G1).", "Each client has nine steps; steps 3, 6 and 9 give something for the whole business (guide G1). A step is earned by a good order, that is a high enough satisfaction score for completeness, recipe and time (guide G3); the score needed was not found.")
sub(F, "| Call for delay: more time once a day |", "| Call for delay: more time once a day, only before you are late, for a money penalty |")
sub(F, "no own recipes, no free placing of machines,", "no own recipes, no free floor plan (only a few wheeled machines can be pushed),")

F = "03-progression-and-economy.md"
line(F, "| Reputation and client tracks |", "| Reputation and client tracks | Every good order for a client (see below) | Perks for the whole business, new styles, titles, more clients | 54 good orders |")
sub(F, "| Money | Every delivered order | Machines, upgrades, the next bakery, decoration, ingredients | no limit |\n", "| Money | Every delivered order | Machines, upgrades, the next bakery, decoration, ingredients | no limit |\n\nA good order is one with a high enough satisfaction score for completeness, recipe quality and time (guide G3). Neither the guides nor the reviews give the number.\n")
sub(F, "- A good spice pays about one and a half times as much (P1183).", "- By one player's estimate a good spice pays about one and a half times as much (P1183).")
line(F, "- **Courier.** 5 percent,", "- **Courier.** 5 percent, double with a tip that brings the risk from 35 percent to zero. What a failed trip costs is told differently: a late delivery with less pay (N646) or no delivery at all (P519, translated); no guide or patch note says which.\n- **Asking a client for more time.** A perk of 5 Min Bakery, once a day and only before you are late, at a money penalty (tooltip in `050-book-after-first-day.jpg`; ZdobywcyGier.eu, 2024-04-02).")
sub(F, "## Pace\n\n| Hours (typical) | Level |", "## Pace\n\nThe hour and level ranges in this table are a guess from single reports: level 10 after eleven orders and 1.6 hours (P550), level 20 after about 5 hours (P173), level 30 after 7 hours (N385), after about 11 (N320) or about 20 (P208).\n\n| Hours (guess) | Level (guess) |")
line(F, "| 0 to 1 | 1 to 8 |", "| 0 to 1 | 1 to 8 | Something new after nearly every delivery | Charm, or anger about tutorial faults |")
line(F, "| Machine-made baguettes and croissants" if False else "| Perks work for everything at once |", "| Perks work for everything at once | The baguette machine's baguettes and croissants score about 15 to 30 percent lower (guide G3) without a word about it; players count it among the faults (N223) or ask why (P297) |")
sub(F, "| Small faults cost little | The right spice sometimes gave a penalty, a fault (N223) |", "| Small faults cost little | The right spice sometimes gave a penalty, a fault (N223) |")

F = "04-art-and-look.md"
line(F, "- The picture edges are a little darker", "- The picture edges are a little darker and the bright spots glow softly. In the ending the glow is turned up so far that yellow and orange burn out (`085-ending-party.jpg`).\n- Weather: hardly any. A light fog lies at the edge of town and in the forest (`083-van-on-forest-road.jpg`; P173). No rain or snow shows in the pictures kept here or is reported in any review, and it is always dark outside. Steam diary no. 64 (2021-02-28) speaks of storms that would not stop deliveries; P952 wishes for rain and a change of day and night (translated).")

F = "05-story-and-characters.md"
line(F, "- **Calm.** About 270", "- **Calm.** About 235 of 1,425 good reviews use words such as relaxing, cosy, calm or healing (word search in many languages). One wrote \"exactly what I need on a busy work day to unwind\" (P374).")
line(F, "Rival bakeries that open and go broke, special orders", "\n".join([
    "- **Promised by the studio:** people in the world and a story mode with extra jobs. In its forum thread \"Suggestions & ideas\" it answered that both will come (22 June 2020, translated from Polish). Neither came, and missing goals and the lack of people are main complaints (09-6, 09-11).",
    "- **Announced in 2019 and 2020:** rival bakeries that open and go broke or take your client (Gamepressure; Steam diary no. 40), special orders such as bread sculptures, foods of Italy, Georgia and Poland (Gamepressure).",
    "- **Only ideas:** fire, broken machines, rats and spiders (Steam diary no. 32, which calls them unusual ideas); in the forum the studio wrote that it was thinking about repairs.",
    "",
    "All of this would have given the days something to tell. None of it came.",
]).replace("\n\nAll of this would have given the days something to tell. None of it came.", "\n\nAll of this would have given the days something to tell. None of it came."))
sub(F, "A clean replacement: a note by the living grandmother herself, who wants to hear how her bread turned out.", "A clean replacement: a note by the living grandmother herself, who wants to hear how her bread turned out. The slip of the Surprise Doughnut (`099-doughnut-fryer-with-step-scores.jpg`, Russian version) calls the recipe real magic, says that learning it is like getting a letter from Hogwarts and asks Mr Wizard to cast his spell (translated): magic, and a name from another author's books. A clean replacement: a note about the secret filling that only the baker knows, and the faces of those who bite into it.")

F = "07-controls-and-interface.md"
line(F, "| Right button |", "| Right button | At an ingredient: take back as much of the last one as the chosen scoop holds (guide G3; N647). With something in the hand: hold and let go to throw. With the trolley bowl: let go (P877) | |")
line(F, "| Q and E |", "| Q and E, or the mouse wheel at an ingredient | Smaller or larger scoop (guide G3) | |")

F = "08-what-players-liked.md"
line(F, "**How often:** about 270 reviews (by hand).", "**How often:** about 235 good reviews use such words (word search in many languages); counted by hand while reading, about 270.")
sub(F, "- \"I adore this game. I find it so satisfying. I have autism and it's just the perfect level of satisfaction.\" (P478, 17 helpful)", "- \"I find it so satisfying. I have autism and it's just the perfect level of satisfaction.\" (P478, 17 helpful)")
sub(F, "**How often:** about 235 reviews (by hand), the largest number after calm.\n", "**How often:** about 235 reviews (by hand), the largest number after calm.\n**Reason:** at that price the faults are forgiven and the hours feel like a bargain: six yuan made P560 overlook them, and P778 finds a lot to do for 1.59 euros.\n")
sub(F, "the small work sounds are nearly always praised, the music rarely (see 06-sound-and-music.md).\n", "the small work sounds are nearly always praised, the music rarely (see 06-sound-and-music.md).\n**Reason:** the sounds make the bread feel real in the hands (P473), and the texts sound as if a person wrote them (P65).\n")
sub(F, "about 150 good reviews dislike it (by hand).\n", "about 150 good reviews dislike it (by hand).\n**Reason:** a change of pace between two bakes, and driving so clumsy that it makes people laugh (P636, P106).\n")
sub(F, "from 67 percent in May to 90 percent in July (Steam history, 2026-12-25).\n", "from 67 percent in May to 90 percent in July (Steam history, 2026-12-25).\n**Reason:** players saw that their complaint was heard and answered within two weeks (P26, P87).\n")
line(F, "| Game*Spark, 2022-05-05 |", "| Game*Spark, 2022-05-05 | Loose time limit, good to play while listening to something else; a job game that somehow calms the heart (translated) |")
line(F, "| Indie Game Reviewer, 2022 |", "| Indie Game Reviewer, 2022 | Highly detailed bakery; the satisfying, relaxing side of baking comes across |")
line(F, "| ZdobywcyGier.eu, 2024-04-02 |", "| ZdobywcyGier.eu, 2024-04-02 | Well-paced economy without grind, tasty-looking goods, dough that rises and browns behind the glass; relaxing play that makes up for the faults (translated) |")
line(F, "Press and players agree on the bakery and on progress.", "Press and players agree on the bakery, on progress and on calm (Game*Spark, Indie Game Reviewer, ZdobywcyGier.eu, and GameGrin for the music). Only SECTOR.sk writes that this is not a game to rest with after a hard day (2022-05-30, translated).")

F = "09-what-players-disliked.md"
line(F, "| 9 | Huge orders by hand |", "| 9 | Huge orders by hand | not counted (about 6 miss a bagel or pretzel machine) | about 22 ask for or miss a bagel or pretzel machine |")
line(F, "| 11 | No shop of your own |", "| 11 | No shop of your own | about 14 | about 35 (about 25 of them wish for one) |")
sub(F, "**How often:** named all the time inside other complaints, and by most magazines.\n", "**How often:** named all the time inside other complaints, and by most magazines.\n**Reason:** the spot that takes a click is tiny, so a piece has to be set down exactly while the clock runs (N503); others put it down to bad hit boxes and haste (N246).\n")
sub(F, "What was the penalty for? No freaking idea.\" (N347)", "What was the penalty for?\" (N347)")
line(F, "- P1181 (translated): studied every new machine", "- P1181 (translated): studied every new machine for a long time; the help book was no use.\n- Nor does the game say that the baguette machine lowers the score (guide G3; P297 asks why).")
line(F, "**What:** orders grow with the level up to 99 pieces,", "**What:** orders grow with the level up to 99 pieces, not with your machines. Croissants are hand work, one puzzle for each piece, until the baguette machine rolls them (which the game never says). Bagels and pretzels have no forming machine at all; for bagels the divider can at least cut the dough (guide G1).")
line(F, "**How often:** about 35 good reviews ask", "**How often:** about 22 good and 6 bad reviews ask for a bagel or pretzel machine or miss one (hits of a search in many languages, read one by one); the croissant shock is a running joke.\n**Reason:** the size of an order follows your level and not your equipment: late in the game \"they only come in HUGE batches\" (N63, on croissants).")
sub(F, "**How often:** about 31 bad and 28 good reviews. Few, but for them it is the end of the game.\n", "**How often:** about 31 bad and 28 good reviews. Few, but for them it is the end of the game.\n**Reason:** the menu has no switch for the blur and no slider for the field of view (N176, P722).\n")
line(F, "**How often:** about 14 bad and 41 good reviews, in all languages;", "**How often:** about 14 bad and about 35 good reviews name it, about 25 of the good ones as a wish, in all languages; Japanese players call it a subcontractor for bakeries (N9, N15, P770, translated).")
sub(F, "Chinese is the second largest language of the reviews.\n", "Chinese is the second largest language of the reviews.\n**Reason:** players call it plain machine translation (N1, N646), so furniture, titles and bread names come out wrong.\n")
sub(F, "(for example P68, P248, P297, P723, P1041, P1415).\n", "(for example P68, P248, P297, P723, P1041, P1415).\n**Reason:** early on one purchase can take all the money, with one loan and no way to reset (N480, P56); later money comes faster than there are things to buy (P248).\n")
sub(F, "**How often:** single voices for each point, together several dozen.\n", "**How often:** single voices for each point, together several dozen.\n**Reason:** the studio stopped working on the game in 2022 (09-5), so cheap repairs like these were never made (guess).\n")
sub(F, "even a player who recommends it writes \"Wait for sale\" (P356).\n", "even a player who recommends it writes \"Wait for sale\" (P356).\n**Reason:** players set the full price against the faults (N387) and against the weakest part, the drive (N704).\n")
sub(F, "machines so close together that the trolley gets stuck. Nothing can be moved.", "machines so close together that the trolley gets stuck. Only a few wheeled machines can be pushed (P1102, guide G1, N223); tables and ovens stay where they are.")
sub(F, "P1140, P1285, P1288, P1356).\n", "P1140, P1285, P1288, P1356).\n**Reason:** the game lays the room out and the player cannot rearrange it (P384, P1356).\n")
sub(F, "**How often:** about eight reviews miss the resting of the dough (N180, N289, P8, P127, P134, P217, P520, P1074); many more feel that the puzzles are empty. P86 is glad that nobody has to wait for dough in a game.", "**How often:** about eight reviews miss the resting of the dough (N180, N289, P8, P119, P127, P134, P217, P1074); many more feel that the puzzles are empty. P86 and P520 see that it is missing and are glad that nobody has to wait for dough in a game.")
sub(F, "One day later the studio said sorry (Steam post, 2022-05-04).", "One day later the publisher Gaming Factory said sorry (Steam post, 2022-05-04).")
sub(F, "| Own shop with counter, customers, tastings | about 41 |\n| Machine for bagels and pretzels | about 35 |\n| Cakes, biscuits, icing, decoration | about 30 |\n| Playing together | about 16 |\n",
       "| Own shop with counter, customers, tastings | about 25 |\n| Cakes, biscuits, icing, decoration | about 22 |\n| Machine for bagels and pretzels | about 22 |\n| Playing together | about 12 |\n")
line(F, "The first four numbers were counted by hand while reading", "The first four numbers come from word searches in many languages whose hits were read one by one, and are rounded; the others are rougher and may miss a few.")

F = "10-similar-games.md"
sub(F, "it has what about 30 reviews of Bakery Simulator miss:", "it has what about 22 good reviews of Bakery Simulator miss:")
sub(F, "about 16 reviews of Bakery Simulator ask for playing together.", "about 12 good reviews of Bakery Simulator ask for playing together.")

F = "11-how-ours-could-be-better.md"
sub(F, "Two in ten friendly reviews speak of calm", "One in six friendly reviews uses a word for calm")
line(F, "Answers 09-6, 08-3. Each machine takes one step", "Answers 09-6, 09-8, 08-3. The original already has this trade-off and hides it: its baguette machine takes about 15 to 30 percent off the score (guide G3), gives no reason, and players ask why or count it among the faults (P297, N223). Ours keeps the trade-off and says it: each machine's price card shows before buying that its goods are many and even, and a little less fine than a good hand's, and the result card names that difference. So the shelf has two kinds, \"from the machine\" (many, cheap) and \"by hand\" (few, dear, for people who know); a machine loaf is another kind of bread, never a spoilt one. Until the end there is a reason to touch dough.")

F = "12-sources.md"
sub(F, "The good spice of all 46 recipes (no bad ones); Steam shows the guide as removed from the community |", "The good spice of all 46 recipes (no bad ones) |")
line(F, "| Forum, list of threads |", "| Forum, list of threads | https://steamcommunity.com/app/1031120/discussions/ | Titles of the pinned threads; of what stands in them only the thread below is used |\n| Forum thread \"Suggestions & ideas\" (pinned, 97 comments; pages 1 and 2 read, 30 comments) | https://steamcommunity.com/app/1031120/discussions/0/1754654746115014626/ | The studio's answers: people and a story mode will come, repairs are being thought about (22 June 2020, translated from Polish); further answers of 2021 and 2022 |")
line(F, "| Bundles |", "| Bundles | https://store.steampowered.com/bundle/25899 | Example of a bundle |\n\nAll four guide pages read (G1, G2, G3 and the achievements guide) show the same two banners, that the item was removed from the community and that it is incompatible with Bakery Simulator. They are taken as part of the page as served to us, not as the removal of one guide (guess).")
sub(F, "| Complete list of gamepad buttons on consoles | Console shop pages, console reviews |\n", "| Complete list of gamepad buttons on consoles | Console shop pages, console reviews |\n| The score at which an order counts as good and moves a client's track | Guides G1 to G3, patch notes, reviews, the result cards in kept pictures (they show 100 percent) |\n| A picture of the options menu, the ingredient shop, the finance page or the window at the door | The kept pictures, the contact sheets of the candidates as far as looked at, PCGamingWiki (only a cover picture) |\n")
line(F, "| Orders in the truck on one day |", "| Orders a day with the truck (there is one truck perk) | Guide G3 (June 2022, before patch 1.3.4): three | Guide G1 (July 2022, version 1.3.4): up to six | Six; the patch notes do not say that the number changed |\n| Upgraded ingredient rack | Guide G3: also orders low items by itself | Guide G1: holds more, nothing else | Holds more; the self-ordering is given with G3's name |\n| A failed courier trip | N646: late, with less pay | P519: the order does not arrive | Both given; not settled |")

F = "images/index.md"
sub(F, "Loaves on two trays and two empty tins on the long wooden table of the third bakery,", "Loaves on two trays, two empty loaf tins on a third tray and three small ones on a fourth, on the long wooden table of the third bakery,")
F = "_work/keep.txt"
sub(F, "Loaves on two trays and two empty tins on the long wooden table of the third bakery,", "Loaves on two trays, two empty loaf tins on a third tray and three small ones on a fourth, on the long wooden table of the third bakery,")

if "--dry" in sys.argv:
    for f, kind, old, new in log:
        if not sys.argv[-1].startswith("--") and not f.startswith(sys.argv[-1]):
            continue
        print("=== %s %s\n- %s\n+ %s" % (f, kind, old, new))
    print("errors:", errors)
    sys.exit(0)
if errors:
    print("NOT WRITTEN")
    for e in errors:
        print(e)
    sys.exit(1)
for f, t in files.items():
    with open(BASE + f, "w", encoding="utf-8", newline="") as h:
        h.write(t.replace("\n", "\r\n"))
    print("written", f)
