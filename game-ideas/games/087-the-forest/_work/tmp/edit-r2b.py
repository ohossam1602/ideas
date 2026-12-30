def r(f,a,b):
    s=open(f,encoding='utf-8').read(); assert s.count(a)==1,(f,s.count(a),a); open(f,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
r("02-content.md","The other 10 are not found.","If all nine are different, 10 are left that are not found.")
r("02-content.md","burning bottles, but less since 2016-12-20 |","burning bottles, but less since December 2016 (news, 2016-12-20) |")
r("02-content.md","Each store takes only its own kind; the one thing that carries several kinds is the log sled.","Each store takes only its own kind; the log sled is the exception.")
r("_work/notes.md","cave numbers, costs of most buildings","cave numbers (only hints for 2, 4, 6 and 7), costs of most buildings")
open("_work/notes.md","a",encoding="utf-8",newline="\n").write("""
## Second repair (2026-12-30)
- Report checks/087-2.md: all 6 gaps and the small things mended by tmp/edit-r2.py and edit-r2b.py (rows tested first at the whole reviews and posts, some reworded).
- Searched once more in all reviews: numbers of caves (only N160, N330, N804), place of the bars (P463, P265), coming back into a game (N338, N546, N684, N832, N995), warm suit, drowning, awards. Found beyond the report: awards for killing a shark (P782) and with the coffee machine (N817), so 10 awards stay unknown, not 12; N338 came back in 2018.
- Coffee machine: N817 speaks of its award, not of a building; 02 corrected.
""")
rep="/home/claude/gmwork/checks/087-2.md"
s=open(rep,encoding="utf-8").read(); assert "## Repaired" not in s
open(rep,"w",encoding="utf-8",newline="\n").write(s.rstrip()+"""

## Repaired

Second repair, 30 December 2026. Every row was tested at the whole review or post first; put in by hand, because some were reworded.

1. **Joining:** mended in 01 (both places), 09-13 and 12. Added N338 (2018), who saw a partner come back at the beginning of the last cave. N995 says "start point", not "plane", so it stands that way.
2. **Tanks:** mended in 02; the nitrogen tanks now stand in 01, step 6, with the note that no source says whether any is in the boss's own room.
3. **Warm suit:** rule and verdicts added in 02 (P578, N335, N725, N933).
4. **Log sled:** several kinds in 02, "Storing", and in 09-3.
5. **"Not found":** cave hints in 02 and 12 (N160 writes "Timmy's door", so the laboratory is marked as a guess; N330 names Cave 7 only together with the sinkhole); bars in 07 and 12; awards in 02 and 12. The search found two more awards, killing a shark (P782) and the coffee machine (N817), so 10 stay unknown, not 12.
6. **Smaller rules:** all put in, in 01 and 02. The pedometer of P49 lay on a foot in the plane. That mutants knock trees with houses over is also told by N502.

Small things: enemies keeping their distance, the boss and burning bottles (P432 still won with them in 2019), places of the bones, limits for bones and watches in 03, the torch that can be put out, the toy robot as a weapon: all put in. The quote in N970 was right and stays.
""")
