import sys,os
root='/home/claude/gmwork/games/069-gang-beasts/'
P=" (Steam post, 2025-02-12)"
R=[
("00-overview.md","Nintendo Switch from September 2021, boxed in December 2021 (only seen as titles of search results)","Nintendo Switch, too (the makers name it: \"Switch only\", Steam post, 2025-08-12), from September 2021, boxed in December 2021 (both dates only seen in titles of search results)"),
("01-gameplay.md","earlier 1 to 4 (Steam post, 2017-09-19) |","earlier 1 to 4 (Steam post, 2017-09-19). More than three can be proved: picture 052 shows a beast with six stars |"),
("01-gameplay.md","and the next stage of the row is loaded (Steam post, 2018-09-13).","and the next stage of the row is loaded (Steam post, 2018-09-13).\n\n**When the stage changes:** after a won round, too, a new stage is loaded since the test build 0.6.0 (Steam post, 2017-09-19). Before that one stayed on a stage until somebody had won there three times (Steam post, 2016-08-05), once (2016-09-07) or, on the makers' servers, twice (2017-04-19)."),
("01-gameplay.md","online, whoever gives no input for some time is removed with the message \"You were kicked due to inactivity\" (Steam post, 2017-04-19; the values were changed on 2019-10-24). After how long was not found.","since April 2017 whoever gave no input for some time was removed online with the message \"You were kicked due to inactivity\" (Steam post, 2017-04-19). In October 2019 the values were changed \"to not kick absent players\" (Steam post, 2019-10-24); in May 2020 an idle player even won a match (N439). After how long it happened, and whether anybody is still removed today, was not found."),
("01-gameplay.md","the more often the head was hit, the longer the beast lies (P652).","the more often the head was hit, the longer the beast lies (P652). A knock-out shows only on the body: it goes limp (P742) and the eyes close; online they stayed open by mistake until February 2025 (Steam post, 2025-02-12)."),
("01-gameplay.md","but since the updates to 2019 only seldom (N374).","but since the updates to 2019 only seldom (N374); the test build of August 2020 made a grip slightly harder still to break and throws slightly stronger (Steam post, 2020-08-05)."),
("01-gameplay.md","Since the full release a beast that holds somebody and jumps loses its hold (N287, February 2018), which ended an old way of taking others along.","One player wrote in February 2018 that a beast that holds somebody and jumps loses its hold (N287). It did not end the double fall: grabbing somebody and going over the edge together is told again and again in later years (N374, 2019; N479, 2020; N524, P545, 2021; N687, 2023)."),
("01-gameplay.md","| under 1.5 to 2 seconds (N116, N186, N369) |","| under 1.5 to 2 seconds (N116, N186, N369); in between, until the patch of 10 January 2017, more than 10 for one player (N184) |"),
("01-gameplay.md","by luck (N749) |\n- Grip:","by luck (N749) |\n\n- Grip:"),
("01-gameplay.md","There is no bar for it, which N475 misses.","It runs down more slowly while the beast moves (Steam post, 2016-04-29). There is no bar for it, which N475 misses."),
("01-gameplay.md","walk through walls (N806)","throw the player through walls and get stuck in them (N806)"),
("01-gameplay.md","No play between different consoles and PC (FAQ, 2020-08-10; N880 in 2025).","No play between different consoles and PC (FAQ, 2020-08-10; N880 in 2025); only for Steam and Oculus, both on the PC, were the servers prepared in September 2016 (Steam post, 2016-09-22)."),
("02-content.md","slippery (P318), leans when players move, wind (Steam post, 2020-12-09)","slippery in July 2018 (P318); since December 2020 more grip, and the ribs no longer stop the players, but it moves more when they do; a wind effect makes that visible (Steam post, 2020-12-09)"),
("02-content.md","Online only since December 2020","Can be played online, too, since December 2020 (Steam post, 2020-12-09)"),
("02-content.md","Ropes were lowered in 2020 to make it easier (Steam post, 2020-09-14)","The height of the ropes was changed in 2020 to make putting out slightly easier (Steam post, 2020-09-14)"),
("02-content.md","ice breaks and melts, buoy tips;","ice breaks and melts, buoy tips; more ice and a much less stable buoy since December 2020 (Steam post, 2020-12-09);"),
("02-content.md","story mode with bosses (announced 2014 and 2015)","story mode with bosses (announced 2014 and 2015, still planned in August 2018: Steam post, 2018-08-09)"),
("04-art-and-look.md","two white ovals as eyes, no pupils, no mouth.","two white ovals as eyes, no pupils, no mouth. The eyes close when a beast is knocked out or idle"+P+"; no kept picture shows it."),
("04-art-and-look.md","- Idle beasts giggle and shake (Steam post, 2015-05-08; P134).","- Idle beasts giggle and shake (Steam post, 2015-05-08; P134) and close their eyes"+P+"."),
("05-story-and-characters.md","with street gangs and bosses (Steam posts, 2014-12-06, 2015-08-30).","with street gangs and bosses (Steam posts, 2014-12-06, 2015-08-30). In August 2018, after the full release, the makers still prepared the game for \"the playset and story game modes\" (Steam post, 2018-08-09)."),
("05-story-and-characters.md","rough talk of strangers online (N929)","unpleasant strangers online (\"mostly toxic or sweaty\", N929)"),
("07-controls-and-interface.md","No health, no grip, no time left.","No health, no grip, no time left. A knock-out shows only on the body: limp, with closed eyes"+P+"."),
("07-controls-and-interface.md","| Steam Deck | runs (P681, P782) | |","| Steam Deck | runs (P681, P782) | |\n| Linux | only 64-bit systems since the engine change of 2020 | Steam posts, 2020-08-05, 2020-12-09 |\n| Macs with M1 | trouble known in March 2021, support promised for later that year; whether it came was not found (posts and reviews searched) | Steam post, 2021-03-18 |"),
("09-what-players-disliked.md","(N297, translated), another found","(N297, translated), another found"),
("09-what-players-disliked.md","shut out of online play altogether (N456);","shut out of online play altogether (N456); players in Russia had trouble getting online without a VPN until January 2019 (Steam post, 2019-01-24);"),
("09-what-players-disliked.md","went the way by which players in Japan, Korea and China had smooth fights: from a home in the same country (N239, N285, N297).","went the way that made fights within Japan smooth (N285), in Korea good for hours (N297) and in China at least playable (N239): a server run by one of the players."),
("09-what-players-disliked.md","far from the makers' servers that was the only good way here.","far from the makers' servers that was the better way here (N239, N285, N297)."),
("09-what-players-disliked.md","jumping off with somebody, insults, cheaters.","jumping off with somebody, cheaters."),
("09-what-players-disliked.md","nobody is sent away except for doing nothing at all;","nobody is sent away for hiding or standing still (N524: three minutes in a corner);"),
("09-what-players-disliked.md","Cross-play was \"looked into\" since 2020 was in work \"between more platforms\" in July 2022 (Steam post, 2022-07-26), and is still only planned (Steam post, 2025-08-12).","Cross-play was being looked into in 2020 (FAQ, 2020-08-10), was in work \"between more platforms\" in July 2022 (Steam post, 2022-07-26) and is still only planned (Steam post, 2025-08-12)."),
("09-what-players-disliked.md","they wait for the approval of the platform owners.","they wait for the approval of the platform owners; the reviewer thinks that this was written about four years ago."),
("09-what-players-disliked.md","| 0.4 for testers | falling |","| 0.4 for testers | 78%, after 81% in July |"),
("09-what-players-disliked.md","| 85 to 90% |","| 85 to 91% |"),
("images/index.md","past round dark birds, over a city drowned in pink fog","past a row of four plain dark balls (what they are was not found), over a city drowned in pink fog"),
("_work/keep.txt","past round dark birds, over a city drowned in pink fog","past a row of four plain dark balls (what they are was not found), over a city drowned in pink fog"),
]
d={}
for f,o,n in R:
    s=d.get(f) or open(root+f,encoding='utf-8').read()
    c=s.count(o)
    if c!=1: print('PROBLEM',c,f,o[:80]); d[f]=s; continue
    d[f]=s.replace(o,n)
for f,s in d.items():
    open(root+f,'w',encoding='utf-8',newline='\n').write(s); print('saved',f)
