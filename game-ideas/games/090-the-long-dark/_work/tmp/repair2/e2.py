import sys; sys.path.insert(0,'/home/claude/run/game-ideas/games/090-the-long-dark/_work/tmp/repair2')
from ed import ed
ed('09-what-players-disliked.md',[
("The 25 P reviews of the first group are mild; what they mostly mean is slow work (P799, P829, P844).","Among the 25 P reviews of this kind are mild ones that only find the work slow (P799, P829, P844)."),
])
ed('00-overview.md',[
("The fourth is trust: 32 % blame the way the studio treats its players.","The fourth is trust, by number the second largest complaint of all: 32 % blame the way the studio treats its players."),
])
ed('03-progression-and-economy.md',[
("13 % of the satisfied praise coming back for years","15 % of the satisfied praise coming back for years"),
])
ed('10-similar-games.md',[
("that 14 % of satisfied players praise (08, point 11)","that 16 % of satisfied players praise (08, point 11)"),
])
t=open('/home/claude/run/game-ideas/games/090-the-long-dark/03-progression-and-economy.md').read()
a=t.index('| Fair | Share | Unfair'); b=t.index('What this means for the curve')
new='''Fair is, to the satisfied, that one's own mistake kills and not the game (08, point 3), that each match counts (point 15), that rules can be chosen (point 19), and that updates came for years without paying again (point 6). Unfair is, to the disappointed, above all the order of selling: a story paid for and awaited for years, then new things for money before the old promise was kept (09, points 1, 5 and 13). The play itself is blamed less often: too much luck and one death (09, point 15), nothing left later (point 8), things that wear out too fast (point 27).

'''
open('/home/claude/run/game-ideas/games/090-the-long-dark/03-progression-and-economy.md','w').write(t[:a]+new+t[b:])
ed('07-controls-and-interface.md',[
("| During a pack fight | morale bar of the timberwolves | then only |\n","| During a pack fight | morale bar of the timberwolves | then only |\n| Lower left, over the needs | a cougar sign, while the music outside changes (namu; in none of our pictures) | in a cougar's ground |\n"),
("The fight by fast clicking, the edge one can't step over, the ring over every job, the many clicks and the silent map: 09, points 10, 19, 20, 22 and 24. Besides:","09, points 10, 19, 20, 22 and 24. Besides:"),
])
ed('05-story-and-characters.md',[
("| talk in silent text boxes, films as moving paintings | all talk spoken and acted, seen through Mackenzie's eyes |\n","| films as moving paintings | films seen through Mackenzie's eyes; how speech changed: 06, section 5 |\n"),
("| one actor for Methuselah and Mathis (MobyGames; Steam thread) | Methuselah has more scenes (P354); Mathis is spoken by Elias Toufexis (GIN, ixbt) |\n","| Methuselah seldom seen | Methuselah has more scenes (P354) |\n"),
])
