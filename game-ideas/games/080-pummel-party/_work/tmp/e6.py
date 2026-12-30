import sys;sys.path.insert(0,'/home/claude/gmwork/games/080-pummel-party/_work/tmp')
from ed import ed
ed('01-gameplay.md',[("| Fake Chests | chests without a goblet stand about, too |","| Fake Chests | chests without a goblet stand about, too (shell game, not for ours, see 11) |")])
ed('02-content.md',[("names showed through walls and fog (N689) |","names showed even through thick fog in a hiding game, probably this one (N689; guess) |")])
ed('05-story-and-characters.md',[("P58 asks for a proper name, because he is too fun and too important \"to be another Hazard\"; N75 simply writes \"the hazard\", the makers \"PummelTown Killer\" |","He is too fun and too important \"to be another Hazard\" (P58, who asks for a proper name). N75 simply writes \"the hazard\", the makers \"PummelTown Killer\" |")])
ed('_work/notes.md',[
("- Unsolved contradictions: turn length (P857 says fixed 15 seconds, pictures 008 and 009 show unlimited); keys","- Turn length is solved: a rule of the room (N675, P198, P475, N955, pictures 008 and 009).\n- Unsolved contradictions: date of the buggy Twitch board (news 15 April 2021; P334 calls the update three days old on 18 June 2021); where the dead come back (news: farthest from the goal; P620: nearest place); keys"),
])
s=open('_work/notes.md',encoding='utf-8').read().rstrip()+"""
- First repair, 2026-12-30: also not found in the saved material: why the picture jerks on some computers, what the bots' level changes and whether it can be changed during a match, health after a revival, which minigames need the arrow keys (N684). No web search was made in the repair (none would have opened a page).

## First repair (2026-12-30)

- All 421 reviews cited in 00 to 10 were printed whole beside the sentences that cite them (`_work/tmp/beside.py`) and read; what didn't fit was mended in all files.
- Points 2b and 2c of LOCAL.md were searched in all reviews (`_work/tmp/ctx.py`) and the news: end and saving of a match, limits of items and keys, difficulty, loss at death, joining, keys and buttons, first quarter of an hour, animation, technical quality, what looks dated, marks "not for ours".
- Recounted with word lists (`_work/tmp/recount.py`): awards 11, bots with approval 35, ugly look 22, jerky pictures 20, remote play 7 against 7.
- Copies of the files before the repair: `_work/tmp/bak/`.
"""
open('_work/notes.md','w',encoding='utf-8').write(s)
