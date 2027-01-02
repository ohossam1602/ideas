D="/home/user/gmwork/games/046-bramble-the-mountain-king/"
p=D+"_work/notes.md"; s=open(p,encoding="utf-8",newline="").read()
new='''## SECOND REPAIR, 2 January 2027 (from checks/046-2.md)
- All 4 gaps, the 14 rows and the small things mended; the list stands in the report under "Repaired".
- Lost saves are two faults: old one (N10 3 May 2023, P55 5 May 2023, P70 18 May 2023; fall-back repaired 10 May 2023) and one never repaired (N230 27 Dec 2024, P460 5 Jan 2025, N247 23 Jan 2025, N328 14 Dec 2025). Same words and dates in 03, 07 and 09 (and short in 00 and 11).
- Found beyond the report: N216, P555, N305, N35, P125 (events that need the checkpoint loaded again), N65 and N282 (boy stuck), P949 (close view cannot be left), N250 and N300 (occult scenes), P84 (blur).
- Helper scripts: _work/tmp/second_repair.py, second_tune.py, second_fix2.py, second_notes.py.

'''
m="## Problems and blockers\n"; assert s.count(m)==1
s=s.replace(m,new+m).rstrip("\n")+'''
- Second repair: the makers' reason against wide screens stands only in one player's words (P350); no statement by the makers themselves is saved. The spot of N413 (vines at the gate) could not be fixed with the walkthrough. P70 does not say when its save was lost (before or after the patch of 10 May 2023). That kulning is a herding call is general knowledge and marked so in 06.
- Checker's report, small slips: P157 does not say that loading helps (only P845 does); P350 itself doubts the makers' reason; N300 and N250 belong to the occult voices, too; P1066 was written in English, so "translated" in 04 was wrong.
'''
open(p,"w",encoding="utf-8",newline="").write(s)
r="/home/user/gmwork/checks/046-2.md"; t=open(r,encoding="utf-8",newline="").read(); assert "## Repaired" not in t
t=t.rstrip("\n")+'''

## Repaired

Second repair, 2 January 2027. Every cited review was read again first.

1. **Lost saves:** now two faults with the same dates in 03, 07 and 09 (short in 00 and 11): the old one (N10, P55, P70; fall-back repaired on 10 May 2023) and the one never repaired (N230, 27 December 2024; P460, 5 January 2025; N247, 23 January 2025; N328, 14 December 2025). The row of P460 in 09 is now the row of this fault; P70 also stands in 08 and 03.
2. **Blur and wide screens:** 07, 09-21, 04 and 11 now say "no switch in the menu, on PC by hand"; motion blur, the ways for wide screens (PCGamingWiki) and the makers' reason are in. The reason is known only through P350, who says that it does not hold; both stand there.
3. **Bugs named:** all five faults are in, with dates. Added from the reviews: N216, P555, N305, N35 and P125 (events that need the checkpoint loaded again), N65 and N282 (stuck), P949 (close view cannot be left). Corrected: only P845 says that loading helps, P157 does not.
4. **Satanic and occult scenes:** in 09-15 with a count, in "Why people stop playing", in 05 and tied to "Drop" in 11. The count is six, not four: N250 and N300 (only a warning) belong to it, too.

**Rows and small things:** all 14 rows are in (the mother in 05 after Wikipedia's wording; kulning marked as general knowledge; `keep.txt` mended with the picture caption). Small things: the rake, the water lilies and the meadow of P559, N206, P936, P312, P1039 and P543 are in. Also found: "translated" behind P1066 in 04 was wrong and is gone.
'''
open(r,"w",encoding="utf-8",newline="").write(t)
