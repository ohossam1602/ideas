import re
p='../images/index.md'; s=open(p,encoding='utf8').read()
a=s.index('89 candidates were looked at'); b=s.index('| File |')
s=s[:a]+"""89 candidates were looked at, 68 kept. Left out: 15 doubles of a scene that is already here, three grey or brown versions of scenes (looks like a player's colour filter, not proven), one fan drawing from the credits, two near-doubles from the prologue. There is no picture here of the world map, the three ability trees, the options, the English menus or the Definitive Edition: no outside page could be opened on this computer, and none of the 89 candidates shows them.

The pictures carry no place names; names with (guess) in the manual follow the look and the players' descriptions. Pictures 019, 022, 035, 046, 047, 050, 055, 057 and 067 are wide strips (1536 x 647) as the player who took them uploaded them; 012, 013, 016, 021, 023, 027, 051, 054, 065 and 068 are between 1280 and 1600 pixels wide, all others are 1920 x 1080.

"""+s[b:]
open(p,'w',encoding='utf8').write(s)
