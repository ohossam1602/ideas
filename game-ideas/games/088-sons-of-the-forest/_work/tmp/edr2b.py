import sys
sys.path.insert(0,'/home/user/gmwork/games/088-sons-of-the-forest/_work/tmp')
from edlib import run
o="(P573, April 2025; N836, June 2026), and so are"
n="(P573, April 2025; N836, June 2026, who remembers only them), and so are"
run('01-gameplay.md',[(o,n)])
run('02-content.md',[(o,n)])
run('07-controls-and-interface.md',[(o,n)])
run('11-how-ours-could-be-better.md',[("If the game shows that one is hidden, no stranger finds one.","If the screen says that the player is hidden, then no stranger comes.")])
run('09-what-players-disliked.md',[
("N303 was set upon while still learning the keys.","N303 was attacked while still learning how the game works."),
("Hiding does not help either: the display says \"0% Visibility\" and they come all the same (N775; also P69, N493).","Three find hiding useless (P69, N493, N775): the display says \"0% Visibility\" and they come all the same (N775)."),
("and says no word of it (N377, N318).","and says nothing of the swarm (N377, N318)."),
])
run('00-overview.md',[("guns, golden armour, demon cave,","guns, golden armour, a plating station that must be built and guarded, demon cave,")])
