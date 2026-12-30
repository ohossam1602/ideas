import sys;sys.path.insert(0,'/home/claude/gmwork/games/080-pummel-party/_work/tmp')
from ed import ed
P=lambda s,l:', '.join(s+x for x in l.split())
ed('09-what-players-disliked.md',[("and a slow computer holds up the whole group while loading (N553).","and one stuck machine holds up or throws out the whole group (N553, N834).")])
ed('10-similar-games.md',[
("- **Worse:** N131 puts it far above Pummel Party, whose steering the review curses; N984 finds its look much better.","- **Worse:** N984 finds its look much better. N131 uses the name only as a unit for how far Pummel Party lies behind the great model."),
("nobody loses all his stars at one blow as there (P181).","one doesn't lose all stars at one blow as there (P181)."),
])
ed('11-how-ours-could-be-better.md',[("| magic and rites, as are the reaper spaces |","| magic and rites |")])
ed('12-sources.md',[
("| P14, P52, P61, P92, P99, P121, P153, P181, P212, P219, P308, P320, P336, P421, P483, P536, P547, P574, P638, P653, P667, P678, P680, P683, P700, P727, P730, P854, P914, P984, P986 | **31** |",
 "| "+P('P',"52 60 61 92 99 121 153 181 212 219 308 320 336 391 402 410 421 483 536 547 549 561 574 638 653 667 678 680 700 727 730 854 914 984 986")+" | **35** |"),
("| N150, N196, N223, N296, N631, N656, N708, N754, N813, N828, N939, N978 | **12** |","| N150, N196, N296, N631, N656, N754, N813, N828, N939, N942, N984 | **11** |"),
("| Look bad (04) | N76, N132, N341, N448, N576, N617, N629, N674, N681, N698, N732, N786, N839, N877, N882, N968, N984 | **17** |",
 "| Look bad (04) | "+P('N',"46 76 132 341 448 514 576 617 629 668 670 674 681 711 732 779 786 839 877 882 968 984")+" | **22** |\n"
 "| Jerky frames, crashes from load, bad optimisation (09-21, 04) | "+P('N',"11 28 33 114 162 190 197 221 222 310 312 500 517 555 580 599 717 725 815 881")+" | **20** |\n"
 "| Remote Play Together works badly or not (09-19) | N102, N140, N238, N295, N329, N678, N903 | **7** |\n"
 "| Remote Play Together recommended (01, 09-19) | P119, P205, P212, P239, P267, P331, P442 | **7** |"),
("Raw hits that were not checked one by one,","""### Word lists behind four of these counts (added at the first repair, 2026-12-30)

| Subject | Side | Words | Raw hits | False, taken out | Added by reading | Result |
|---|---|---|---|---|---|---|
| Bots with approval | P | bot(s) / AI / 机器人 / 人机 / 电脑 / ботами / ботов | 65 | P9, P14, P18, P27, P56, P62, P96, P106, P182, P229, P231, P315, P350, P371, P432, P472, P516, P518, P533, P543, P599, P646, P679, P683, P731, P769, P798, P863, P887, P889, P918, P935 | P336, P984 | **35** |
| Awards at the end | N | 结算 / random trophies / pummel awards / end of game awards / al final de la partida / 结尾给奖励 / в конце / after the game | 14 | N133, N247, N821 | none | **11** |
| Look bad | N | ugly / 丑 / feio / некрас / не приятная в графике / graphics / gráficos / grafiki / 画面 / 美术 / visual(s) / art direction / art assets / character design / low-poly / безлик | 34 | N49, N56, N103, N197, N239, N312, N323, N335, N408, N566, N750, N999 | none | **22** |
| Jerky frames, load, optimisation | N | fps / frame rate / frame drop / 掉帧 / 优化 / optimis / optimiz / otimiz / stutter / freezer / pesado / 显卡 / 1080ti | 24 | N331, N554, N628, N850 (they mean the servers) | none | **20** |

Remote play: remote play / remote / 远程 / remoto in both sides, every hit read; N186, N323 and P758 don't count, P641 only says that it can't be mixed with the online mode.

Raw hits that were not checked one by one,"""),
("| Official name of the desert board |","| Why the picture jerks on some computers; whether the bots' level can be changed during a match; health after a revival; sets of button settings | news, reviews, pictures | not found |\n| Official name of the desert board |"),
])
