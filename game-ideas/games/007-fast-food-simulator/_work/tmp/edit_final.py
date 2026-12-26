import io,sys
B="D:/Omar Games/games/007-fast-food-simulator/"
def edit(f,pairs):
    p=B+f; t=open(p,encoding="utf-8",newline="").read()
    nl="\r\n" if "\r\n" in t else "\n"
    for a,b in pairs:
        a2=a.replace("\n",nl); b2=b.replace("\n",nl)
        n=t.count(a2)
        assert n==1,(f,a[:60],n)
        t=t.replace(a2,b2)
    open(p,"w",encoding="utf-8",newline="").write(t); print("ok",f,len(pairs))

edit("00-overview.md",[
("Everything unlocked after 10 to 15 hours in a group, all achievements in 15 to 20 hours (reviews)",
 "Everything unlocked after 10 to 15 hours, in quick groups after 7 to 12; all achievements in 15 to 20 hours (reviews)"),
("Only a hamburger and a double hamburger exist, plus a chicken burger, yet nearly every order is different.",
 "There are only three burgers (single, double and chicken), yet nearly every order is different."),
])

edit("01-gameplay.md",[
("- **Patience:** a hidden clock. One solo player measured 2.5 minutes until the order is taken and 3.5 minutes until the food is there (review, July 2026). It runs differently on each difficulty step; on Easy it never ends.",
 "- **Patience:** a hidden clock that nothing in the kitchen shows. Its length depends on the difficulty step (table under Difficulty). One solo player timed 2.5 minutes until the order is taken and 3.5 minutes until the food must be there (review, July 2026), close to the Normal values."),
("""| Step | Since | Effect as far as known |
|---|---|---|
| Easy | launch | guests never lose patience |
| Normal | 0.2.0 | fewer guests and longer patience than before, made for single players |
| Hard | the old Normal | full stream of guests |
| Very hard | the old Hard | three practised players just manage it up to the last level (Japanese review, February 2026) |
| Nightmare | the old Very hard | feels like five orders a second (Brazilian review, own translation); a team of three satisfied 30 of 100 guests |
""",
"""| Step | Since | Patience at till / for food (min) | Effect as far as known |
|---|---|---|---|
| Easy | launch | endless / endless | guests never lose patience |
| Normal | 0.2.0 | 2:45 / 3:30 | fewer guests and longer patience than before, made for single players |
| Hard | the old Normal | 2:10 / 2:35 | full stream of guests |
| Very hard | the old Hard | 1:50 / 2:05 | three practised players just manage it up to the last level (Japanese review, February 2026) |
| Nightmare | the old Very hard | 1:15 / 1:30 | feels like five orders a second (Brazilian review, own translation); a team of three satisfied 30 of 100 guests |

The patience times come from a player's Steam guide, "Customer's patience guide", tested on every step in January 2025; whether later patches changed them was not found. The first clock runs from arrival until the order is taken, then a new, longer one until the food is on the table. A drive-thru guest has only one clock, the first value, from arrival until the bag is handed out.
"""),
("""| Guest waits for the till | about 2.5 minutes | review, July 2026 |
| Guest waits for food | about 3.5 minutes | same |""",
"""| Guest waits for the till | 2:45 (Normal) down to 1:15 (Nightmare) | Steam guide, January 2025 |
| Guest waits for food | 3:30 (Normal) down to 1:30 (Nightmare) | same |"""),
])

edit("02-content.md",[
("| `024` to `027` |","| `024`, `025`, `027` |"),
("| Clean Restaurant | throw rubbish away |","| Clean Restaurant | throw something away and take it to the dumpster |"),
("| Happy Customers | a day on which every guest leaves content |","| Happy Customers | every guest of a day leaves content; easiest on day one with about 12 patties ready |"),
("| Frostbite (hidden) | not stated anywhere found; guess: stay locked in the cold room |",
 "| Frostbite (hidden) | \"Get locked in the freezer and feel the cold take over\": close the cold-room door behind you, wait some seconds, try to leave (one guide, which managed it only in a multiplayer game) |"),
("| You Are Fired! | dismiss an employee |","| You Are Fired! | hire and dismiss at once (level 5) |"),
("| Hoarder | spend 1,000 dollars in one purchase |","| Hoarder | spend 1,000 dollars in one purchase (possible from about level 10) |"),
("| Business Growing | own 5,000 dollars |","| Business Growing | own 5,000 dollars (the guide's author: well after level 30) |"),
("| Famous & Fabulous | highest popularity |","| Famous & Fabulous | highest popularity (that author: about level 29) |"),
("| Drink Roulette (hidden) | serve a cup with all drinks mixed |","| Drink Roulette (hidden) | serve a mixed cup instead of the ordered drink (from level 5) |"),
("| Lactose Intolerant (hidden) | serve a coffee cup filled only with milk |","| Lactose Intolerant (hidden) | serve a full cup of milk instead of coffee (from level 23) |"),
("Sources: Steam for the open ones, Wemod for names and shares of the hidden ones, KosGames for two solutions (all 2026-12-25).",
 "Sources: Steam (open ones), Wemod (names and shares of the hidden ones), KosGames and a Steam guide, \"Full Achievement Guide\" of December 2025 (how to earn them); all read 2026-12-25."),
("- The way to earn \"Frostbite\".","- Whether \"Frostbite\" can be earned alone, and whether the patience times of January 2025 still hold."),
("2,031 reviews, 120 pictures.","2,031 reviews, 150 pictures."),
])

edit("03-progression-and-economy.md",[
("| 31 and up | the counter runs on (34, 48, 50, 70 were seen or named), nothing new comes | reviews, pictures |",
 "| 31 and up | the counter runs on (pictures show up to level 80, `103`), nothing new comes | reviews, pictures |"),
("Pictures of late saves show 2,000 to 6,500 dollars.",
 "Pictures of late saves show 2,000 to 6,500 dollars, one at level 80 shows 17,777 (`103`)."),
])

edit("04-art-and-look.md",[
("Everything here was seen in the 97 kept pictures","Everything here was seen in the 100 kept pictures"),
("Own hands or arms are in none of the 97 pictures","Own hands or arms are in none of the 100 pictures"),
("Each product has one colour and one outline, so a tray is checked at a glance.",
 "Each product has one colour and one outline, so a tray, or a counter with dozens of portions (`099-counter-full-of-finished-food.jpg`), is checked at a glance."),
("brown brick pattern (`008-dining-room-new-design.jpg`).","brown brick pattern (`008-dining-room-new-design.jpg`, `104-word-wall-and-numbered-tables.jpg`)."),
("striped or checked aprons, caps with a headset.","striped or checked aprons, caps with a headset (`102-kitchen-in-service-level-35.jpg`)."),
])

edit("08-what-players-liked.md",[
("walking on the buns, a cold room full of onions (pictures `054` to `059`).",
 "walking on the buns, a cold room full of onions, a chess board laid out of food (pictures `054` to `058`, `103`)."),
])

edit("09-what-players-disliked.md",[
("too many new things arrive together at level 15, and the game explains neither the drive-thru nor coffee.",
 "too many new things arrive together at level 15; the game says little about the drive-thru and has no lesson for coffee."),
])

edit("12-sources.md",[
("| https://steamcommunity.com/app/2916430/guides/ | list of guides with their first lines |",
 "| https://steamcommunity.com/app/2916430/guides/ | list of guides with their first lines |\n| https://steamcommunity.com/sharedfiles/filedetails/?id=3411187715 | player guide \"Customer's patience guide\" (January 2025): patience on each difficulty step |\n| https://steamcommunity.com/sharedfiles/filedetails/?id=3628801983 | player guide \"Full Achievement Guide\" (December 2025): how to earn the achievements |\n| players' screenshots on steamcommunity.com (single addresses in `images/index.md`) | 28 pictures: late game, menus, other languages |"),
("https://www.steamspy.com/app/2916430, https://playtracker.net/insight/game/214606 | playing time |",
 "https://www.steamspy.com/app/2916430, https://playtracker.net/insight/game/103150 | playing time |"),
("https://playtracker.net/insight/game/103150 (that other game).",
 "https://playtracker.net/insight/game/214606 (that other game). https://www.4gamers.com.tw/news/detail/68988/fast-food-simulator-steam-start-to-early-access-positively-feedback (only the headline came through)."),
("| steamcommunity.com (guides, discussions) | long pauses because of too many requests | see \"Not found\" |",
 "| steamcommunity.com (guides, discussions) | long pauses because of too many requests; in the end two guides were read | the other guides and the discussions |"),
("| refuse programs | the way to earn \"Frostbite\" |","| refuse programs | a second description of how to earn \"Frostbite\" |"),
("| Web search | the shared daily amount was used up from about 01:08 on | a second search round for interviews and further reviews |",
 "| Web search | the amount shared by all was often used up during the night | perhaps further interviews and reviews |"),
("the exact level of three goods, patience of guests in seconds for each difficulty.",
 "the exact level of three goods, whether the patience times of January 2025 still hold."),
])
