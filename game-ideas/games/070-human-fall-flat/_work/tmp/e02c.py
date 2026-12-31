import sys; sys.path.insert(0,'/home/user/gmwork/games/070-human-fall-flat/_work/tmp')
from ed import run
run('02-content.md',[
("the update is \"very sweet\" for one player (translated, P244)","the update looks \"very sweet\" to one player (translated, P244)"),
("dodge lasers, blow a hole in the wall with a cannon, blow up a vault, switch off the alarm;","dodge lasers, blow a hole in the wall, blow up a vault, switch off the alarm (a cannon belongs to the level, news 2024-09-26);"),
("named in nine negative reviews, more than any other Extra Dream (own count: N285, N300, N590, N598, N602, N607, N613, N616, N644)",
 "named in nine negative reviews (own count: N285, N300, N590, N598, N602, N607, N613, N616, N644)"),
("Own count of negative reviews that name a level as a low point: Water 11, Tower 9, Test Chamber 8 (N300, N520, N604, N675, N852, N854, N860, N861), Museum 7 (N613, N785, N789, N798, N806, N813, N986), Port 5 (N9, N703, N713, N717, N758). Water hurts through steering, the later ones through exact jumps and faults.",
 "Own count of negative reviews that name a level as a low point: Water 11 (two of them, N688 and N952, speak only of boats), Tower 9, Test Chamber 8 (N300, N520, N604, N675, N852, N854, N860, N861; N872 describes the same faults without a name), Museum 7 (N613, N785, N789, N798, N806, N813, N986), Castle 6 (N63, N194, N198, N665, N761, N830), Port 5 (N9, N703, N713, N717, N758). Water hurts through steering, Tower and Museum through exact jumps, Test Chamber and Port through faults."),
# lobbies
("fireworks (`072-…`, `073-…`; news 2021-12-15). Achievement for landing with the snowboard in a stone circle, called almost impossible (N302, P407) |",
 "fireworks (`072-…`, `073-…`; news 2021-12-15). Friends drive the train, hand out presents and fire at each other (P549). Achievement \"decorate the lobby\"°: land with the snowboard in a stone circle; more than a hundred tries didn't unlock it (N302, P407) |"),
# contests
("| Level contests, January and April 2020 (title only) | 10,000 USD | Thermal, Factory |","| X |") if False else
("| Level contests | January and April 2020 (title only) | 10,000 USD | Thermal, Factory |",
 "| \"Worldwide Workshop\" contest or contests | before April 2020; by 22 February 2020 two contests with 10,000 USD had been held (P340) | 10,000 USD | Thermal (called the first prize-winning level), Factory and Golf are winners (titles only). Which contest gave which level isn't known |\n| New level contest | announced 23 January 2020 (title only) | 10,000 USD | result not found |\n| New level contest | announced 27 April 2020, together with Golf (title only) | 10,000 USD | result not found |"),
# achievements
("gather gems on a heap (P111); decorate the lobby°, zipline°, rolling° (P407);",
 "gather gems on a heap (P111); decorate the lobby° (the snowboard landing of the Christmas lobby, see section 2; N302), zipline° and rolling° (P407); ride so many metres in a rubbish bin, done by hopping while holding its rim (P67);"),
# updates
("| 2018-10 | no more updates for Linux; Linux and Windows players can't meet online (N288) |",
 "| 2018-10 | no more updates for Linux; Linux and Windows players can't meet online (N288). What this means today: section 8 |"),
("| 2021-04 | PS5, Xbox Series |","| 2021-04-20 | PS5 and Xbox Series announced, free for owners of the older version |"),
# versions
("- **Switch 2 Edition:** March 2026",
 "- **Linux today:** on a Linux computer Steam still installs the old Linux version by itself (N894, N962). It lacks the later levels (N920), runs alone (N964), but can't meet other players (N894, N900, N945, N964). Forcing Steam's Proton layer loads the current Windows version and brings back playing together (N900, N962). Nothing in the game tells the buyer (N945).\n- **Mac:** still served (store), but one player found that no Xbox or PS4 pad works there, and got no answer from the publisher for months, though the shop page promises full controller support (N845, July 2025).\n- **Switch 2 Edition:** March 2026"),
])
