import sys
B="/home/claude/gmwork/games/080-pummel-party/"
def ed(f,rows):
    s=open(B+f,encoding="utf-8").read()
    for o,n in rows:
        c=s.count(o)
        if c!=1: print("LEFT",c,f,o[:80]); continue
        s=s.replace(o,n); print("ok",f,o[:50])
    open(B+f,"w",encoding="utf-8",newline="\n").write(s)
ed("01-gameplay.md",[
("The whole group had to leave, one player opened a new room and loaded the save, and everybody had to take the same place in the lobby as at the start (P29, N88, N133, N270).","The whole group had to leave, one player opened a new room and loaded the save, and all joined again (P29, N88, N270). Everybody had to take the same place in the lobby as at the start, which the game didn't show (N133)."),
("Hard is the strength that all bots had in the first week; on higher levels they play better in Barn Brawl and Elemental Escalation (news 2018-09-27), and P483, too, finds them better there.","Hard is the strength that all bots had in the first week; the same patch improved them in Barn Brawl and Elemental Escalation on the higher levels only, in Acidic Atoll in general (news 2018-09-27). P483, too, finds them better on higher levels."),
])
ed("03-progression-and-economy.md",[("dropped keys of a dead player;","dropped keys of a dead player (whether a plain hit makes one drop some, too, is open, see 01);")])
ed("02-content.md",[("what it does was not found.","what it does was not found. The note compares its message with the one at the chest, with a speaker's name and picture, so the reaper space may be meant, where the little reaper speaks (guess; P14, P356).")])
ed("00-overview.md",[("walk over a board, roll a die and try","walk over a board, roll a die (not for ours, see 11) and try")])
ed("09-what-players-disliked.md",[("- **State:** better, not mended. Rejoining came","- **State:** better, not mended. In April 2020 a match could still hang for good at the die of a player who had dropped out (P184). Rejoining came")])
ed("_work/notes.md",[
("what the bots' level changes and whether it can be changed during a match,","whether the bots' level changes their play on the board and whether it can be changed during a match,"),
("lowest number of the die (P92","whether a plain hit costs keys (P14 yes; P207 and N323 can be read that way; N212, P574, P621, N666 name only death; news 2020-06-25 doesn't settle it); lowest number of the die (P92"),
])
s=open(B+"_work/notes.md",encoding="utf-8").read().rstrip("\n")
s+="""

## Second repair (2026-12-30)

- Five gaps of `checks/080-2.md` looked up in the whole reviews and the saved news and mended, with the small things: keys lost by a plain hit now stand as open (01, 03); the way back before July 2024 (01, 09); bots' level (01, news 2018-09-27); swap made faster on 19 September 2019 (02, 04, 09); points in tens, shop, N7 (01, 02, 06).
- Searched for later complaints that the swap is slow: none but N38. No web search.
"""
open(B+"_work/notes.md","w",encoding="utf-8",newline="\n").write(s)
