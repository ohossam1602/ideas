B='/home/user/gmwork/games/085-raft/'
def r(p,a,b):
    s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,s.count(a),a[:60])
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
r(B+'01-gameplay.md',"Anglerfish do not come back (N903, P653) |","Anglerfish do not come back until you load again (N903, P653) |")
r(B+'09-what-players-disliked.md',"A raft that has only drifted out of sight is not lost: who dies wakes on it (P67, P152, P226, N615; `01-gameplay.md`, section 1).","P577, P507 and N767 also call a raft that drifted away the end, but who dies wakes on it again (P67, P152, P226, N615; `01-gameplay.md`, section 1).")
s=open(B+'_work/notes.md',encoding='utf-8').read()
a="State 2026-12-29: ALL DONE, first repair done too"
assert s.count(a)==1
s=s.replace(a,"State 2026-12-29: ALL DONE, second repair done as well (4 gaps of checks/085-2.md, see its section Repaired); first repair done too")
m="\n## Store and Steam facts (store.md"
assert s.count(m)==1
i=s.index(m)
add="""- Second repair (2026-12-29): `gm reviews` prints only the first 2,500 signs of a review; the passages of long ones (P152, N903, P284, N17) stand further back. `_work/tmp/ctx.py NUMBER "words"` shows them from raw.jsonl.
- Raft drifted away: players disagree. End of the world: P577, P507, N151, N390, N767, P992. Won back by dying: P67, P152, P226, P262, N615. Both sides are given. Nobody tells whether "Unstuck" reaches a raft that is far away.
- P355 names the battery charger among the machines after the last mission of chapter 2, P152 found its jumper cables in Caravan Town: both told, not settled. Place of the metal detector still open.
- News post of 2020-11-27 is saved cut in the middle of the answer about new music, so the music producer's name is missing.
"""
s=s[:i].rstrip('\n')+'\n'+add+s[i:]
open(B+'_work/notes.md','w',encoding='utf-8',newline='\n').write(s)
R='/home/user/gmwork/checks/085-2.md'
t=open(R,encoding='utf-8').read(); assert '## Repaired' not in t
t=t.rstrip('\n')+"""

## Repaired

Second repair, 29 December 2026. Every cited review and post was read again in its full text before a row went in.

- **Gap 1 (raft drifted away):** mended in `01` sections 1 (own row), 8, 16, 17 and 20 and in `09`-5 and `09`-6. Both sides stand there. Further voices found: P67, P262 and N615 (2023, after 1.0) also got back by dying; N390 and P992 also call it the end; P356 says that the game does not bring the raft back by itself. "Unstuck": N495 and N172 came to the raft, on Balboa to one beach (N977, P356); that nobody tells it of a raft far away is said. P799 is in.
- **Gap 2 (enemies come back):** mended in `01` section 11. N467 added for the ship; N497 and N885 name no place, so they are not told as a rule of story places. Anglerfish return only after loading again (as in section 7).
- **Gap 3 (two rules with a wrong cite):** mended in `01` sections 2 and 6. Cold: the row is replaced by a real source, P127 (2019: the figure feels neither cold nor heat nor sun), with N137 for illness; for the snow island it stays "searched, not proven". Arrows: N518 told rightly, N85 (15 to 17 stone arrows) and N940 added.
- **Gap 4 (left out):** all in. P355 in `02` section 1 and 2.5 (it also counts the battery charger, against P152: both told); makers' answers of 2020-11-27 in `01` section 8 and `06`; batteries in `01` section 14 and `07` section 3 (N979 of 2026 says the same, so it still held); five colours in `02`; painted arrows in `04`, `02` 2.5, `images/index.md` and `keep.txt`.
- **15 rows:** all looked up and all in, nine of them with a wording closer to the source or with one more cite; none was wrong.
- **Small things:** Olof (N598 trips and is caught, N956 jumps down) in `05`; N17 in `06` section 1; patch of 2024-12-06 in `02` section 12; N250 in `01` section 17 (it does not name the mode). `09`-5 left as it was. The points named as still open stay open and marked.
- `gm check`: form complete. `gm quotes`: 81 of 81 found.
"""
open(R,'w',encoding='utf-8',newline='\n').write(t)
