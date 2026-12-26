def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:60]); return t.replace(a,b)
p='12-sources.md'; t=open(p,encoding='utf-8',newline='').read()
t=rep(t,'| https://steamcommunity.com/app/621060/guides/ | list of players\' guides: what players feel they need help with | 01, 09 |','''| https://steamcommunity.com/app/621060/guides/ | list of players' guides: what players feel they need help with | 01, 09 |
| https://steamcommunity.com/sharedfiles/filedetails/?id=2114760715 | player guide "Earn Money Faster & Maximize Profits" (updated 2021-10-11): value of used parts, PC Bay, budget tolerance | 01, 03 |''')
t=rep(t,'| https://www.pcbuildingsim.com/ | official site; today it shows the second part (version 1.18, platforms, more than 1,200 parts) | 00, 10 |','''| https://www.pcbuildingsim.com/ | official site; today it shows the second part (version 1.18, platforms, more than 1,200 parts) | 00, 10 |
| https://jacobwklein.github.io/PC-Building-Simulator/HTML-Calculator/Current-Version/PC-Building-Simulator-HTML-Calculator.html | players' calculator that carries the game data of version 1.15.3: 3DMark formulas, watts, and for every processor, card, mainboard, memory set, case and drive its price, unlock level and score (the mod's parts left out) | 01, 02, 03 |
| https://www.magicgameworld.com/?p=17046 | list of 3DMark results of 2018, used to test the formula (67 of 69 fit within one point) | check of 01 |
| https://codingace.net/general/pc_building_simulator_3dmark.html and https://www.yekbot.com/pc-building-simulator-all-3dmark-scores/ | other score tables; looked at, nothing taken | none |
| https://jacobwklein.github.io/ | index page of the calculator's author | none |
| https://www.pcgamer.com/pc-building-simulator-is-gaining-the-ability-to-benchmark-your-proposed-build | 2017 news: the benchmark maker Futuremark joins, scores are to be emulated from real results | background |
| https://www.xbox.com/games/store/pc-building-simulator/9PGTZH51B3S8/0010 | age mark 3+, Play Anywhere | 00 |
| https://www.nintendo.com/games/detail/pc-building-simulator-switch/ | Switch: 7.5 GB, play modes, touch screen, nine languages, add-on prices, Switch 2 | 00, 07 |
| https://www.nintendo.com/en-gb/Games/Nintendo-Switch-download-software/PC-Building-Simulator-1615905.html | PEGI 3, release 13/08/2019 | 00 |
| https://store.playstation.com/en-gb/concept/233730 | price 14.99 GBP, ratings, ten languages | 00 |''')
t=rep(t,'93 pictures from 33 addresses','100 pictures from 40 addresses')
t=rep(t,'| https://store.epicgames.com/achievements/pc-building-simulator | refuses | the same |','''| https://store.epicgames.com/achievements/pc-building-simulator | refuses | the same |
| https://steamhunters.com/apps/621060/achievements, https://www.xboxachievements.com/game/pc-building-simulator/achievements/ and https://completionist.me/steam/app/621060/achievements | refuse | the same |
| https://github.com/jacobwklein?tab=repositories | refuses | nothing (the calculator itself was read) |
| https://apps.apple.com/us/app/pc-creator-2-computer-tycoon/id1550039739 | asked for a pause | Apple's ratings of the phone rival |
| https://steamcommunity.com/sharedfiles/filedetails/?id=1794584293 | asked for a pause | a second achievement guide |''')
t=rep(t,'| Final number of parts | Steam, official site, Wikipedia, Namuwiki, patch notes |','| Total number of parts (the calculator counts 1,395 in six groups; coolers, fans, power supplies, loop parts and peripherals are not in it) | Steam, official site, Wikipedia, Namuwiki, patch notes, the calculator |')
t=rep(t,'| European age rating (PEGI) | PlayStation Store (US), PCGamingWiki, Wikipedia |','| PEGI number of the PC, PlayStation and Xbox versions (the Switch version has PEGI 3) | PlayStation Store, Xbox store, PCGamingWiki, Wikipedia |')
t=rep(t,'The shared budget for web searches (1,000 for all manuals together) was used up at 01:13; later pages were reached only through known addresses and links.','The shared budget for web searches (1,000 for all manuals together) ran out at 01:13; searches worked again later that morning and were used for a few open points (scores, store pages, age rating). Other pages were reached through known addresses and links.')
open(p,'w',encoding='utf-8',newline='').write(t); print('ok')
