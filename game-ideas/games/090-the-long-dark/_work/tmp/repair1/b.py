import json
R={}
R['05-story-and-characters.md']=[("Mackenzie tells them to close it. Convicts with torches run at the armed heroes and fall (told by players: two of them in N335; N929 counts six in the scene). Then the door shuts.","Mackenzie tells them to close it. They do. Convicts with torches run at the armed heroes and fall (told by players: two of them in N335; N929 counts six in the scene).")]
R['02-content.md']=[("The studio changed prices twice, batteries on 16 December 2024, and brought in peaches, carrots and potatoes on 27 May 2025, so older guides differ;","The studio made swaps that ask for batteries cheaper on 16 December 2024, and on 27 May 2025 it brought in peaches, carrots and potatoes and changed some costs, so older guides differ;")]
R['07-controls-and-interface.md']=[("| G | cooking screen (since 24 June 2024) |","| G | cooking screen (news 24 June 2024) |")]
S='https://steamdb.info/patchnotes/'
R['12-sources.md']=[
("Long posts were cut there at about 3,500 characters, so some change lists are incomplete.","Long posts were cut there at about 3,500 characters; the most important change lists since December 2022 were therefore read again whole on SteamDB (below)."),
("| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 2026-12-25 | 2,000 reviews from ten equal periods |","""| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 2026-12-25 | 2,000 reviews from ten equal periods |
| https://www.exophase.com/game/the-long-dark-steam/achievements/ | 2026-12-29 | All 87 achievements with aims, shares of the players it follows (02, 03, 09, 11) |

**The studio's change lists, whole, as SteamDB keeps them** (read 29 December 2026; cited in the text as *news* with the date):

| Address | Version, date | What came from it |
|---|---|---|
| """+S+"""10143117 | 14 December 2022 | Finds spread anew, rifles rarer, does (02) |
| """+S+"""10888573 | 30 March 2023 | Bunkers, acorns, beach finds |
| """+S+"""11507796 | 2.17, 21 June 2023 | Fishing, recipes |
| """+S+"""11583302 | 2.19, 28 June 2023 | Decay of oil, salt, flour |
| """+S+"""12243327 | 2.23, 26 September 2023 | Wolves and fires, drinking from the pot (01) |
| """+S+"""13221996 | 2.27, 24 January 2024 | Rabbits and ptarmigan by bare hand, scurvy as a setting (01) |
| """+S+"""14750005 | 2.28, 24 June 2024 | Misery, Cheat Death, key G (01, 07) |
| """+S+"""14925473 | 2.31, 4 July 2024 | Misery's last stage |
| """+S+"""15191629 | 2.32, 7 August 2024 | Cheat Death |
| """+S+"""16548171 | 2.33, 2 December 2024 | Animals' places set anew, cougar (01) |
| """+S+"""16740202 | 2.36, 16 December 2024 | Timberwolves fewer, cheaper swaps (01, 02) |
| """+S+"""17697183 | 2.40, 19 March 2025 | Weak ice and carcasses, pemmican (01, 02) |
| """+S+"""18590607 | 2.42, 27 May 2025 | Meat and tins last longer, ruined food, swaps (01, 02) |
| """+S+"""18774559 | 2.44, 10 June 2025 | Lost sledges |"""),
("114 addresses, all read on 29 December 2026.","122 addresses, all read on 29 December 2026."),
("| https://www.thelongdark.com/?p=1194 |","""| https://thelongdark.com/?p=4702 | Part Five of *Tales*: two feats (02) |
| https://www.thelongdark.com/?p=4769 | Part Six: the cougar of today, trader, animals (01) |
| https://www.thelongdark.com/?p=4737 | Diary of October 2024, second address: cougar and trader can be left out (01) |
| https://www.thelongdark.com/?p=1194 |"""),
("Episode Five; read twice, for tasks and for the story","Episode Five; read three times, for tasks, story and names"),
("| https://steamcommunity.com/app/305620/discussions/16/599638390296650381 |","""| https://steamcommunity.com/app/305620/discussions/16/599638390296574878 | Thread on the second cougar, with answers of the studio, December 2024 (01) |
| https://steamcommunity.com/app/305620/discussions/4/599638172337498058 | Players on the cougar's first coming and on the settings at the start, December 2024 (01) |
| https://steamcommunity.com/app/305620/discussions/16/599638390296650381 |"""),
("| https://www.pcgamesn.com/the-long-dark/update-visuals |","""| https://www.pcgamer.com/the-long-darks-european-rating-has-been-raised-to-pegi-16-wont-affect-pc-players | Age rating in Europe, 28 July 2017 (00) |
| https://www.esrb.org/ratings/35633/the-long-dark/ | Age rating in North America (00) |
| https://pro.imdb.com/title/tt4016952 | Cast; stored copy of unknown date (06) |
| https://shacknews.com/article/142391/the-long-dark-raphael-van-lierop-interview-2024 | The director on cougar and trader, 30 November 2024 (01) |
| https://www.pcgamesn.com/the-long-dark/update-visuals |"""),
("| nexusmods.com, page of a mod |","| https://www.theclick.gg/?p=108827 (notes on version 2.60) | Error | The change list of 5 November 2026 whole; our copy is cut |\n| nexusmods.com, page of a mod |"),
("Fandom wiki of the game | Known","Fandom wiki of the game, and a copy of it on another address | Known"),
("cooking times of today; odds","cooking times of today; how fast meat and tins spoil since May 2025; what the voyage to Cauldron Island costs since 8 December 2026; odds"),
]
json.dump(R,open('_work/tmp/repair1/b.json','w'))
