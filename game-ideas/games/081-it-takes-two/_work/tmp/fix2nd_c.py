B='/home/user/gmwork/games/081-it-takes-two/'
for f,o,n in [
('04-art-and-look.md','| red metal box | 033, 030 |','| red metal box | 033; 030 probably (guess) |'),
('10-similar-games.md','fairy-tale platform riddles with different gifts for each figure (N643, N760; also in the ChatGPT list in P968).','fairy-tale platform riddles with different gifts for each figure (general knowledge, not proven here); N643 and N760 name it for people who want more challenge or freedom, P968 only in its ChatGPT list.'),
('_work/notes.md','- Vacuum: throws the pair into the air at the start (P42);','- Vacuum: throws the pair into the air at the start (P42) [second repair: P42 means the start of the game and names no attack];'),
('_work/notes.md','Prison follows (N47, P280 point 10).','Prison follows (N47, P280 point 10) [second repair: N47 names no prison, N126 does].'),
]:
    t=open(B+f,encoding='utf-8').read(); assert t.count(o)==1,(f,o,t.count(o)); open(B+f,'w',encoding='utf-8').write(t.replace(o,n))
open(B+'_work/notes.md','a',encoding='utf-8').write('''
## SECOND REPAIR (2026-12-30): the 8 gaps and 37 rows of check 2
- Every row was looked up in the full text of its review before it went in. All numbers beside the changed ones were tested too. Copies of the files before this repair: `_work/tmp/bak2/`; script: `_work/tmp/fix2nd.py`.
- Found while testing, beyond the report: N43 and N82 name no torn ear (N71, N126, N170 do, N293 saw it pinned); N449 is the only voice on advertisements of the EA program; P17 only feels lonely, does not give up; in picture 050 May wears a dark case with lit blue figures (most likely the wrist watch of P280), 023 shows the same case; the figure 94 / 16 counts "music", "soundtrack" and their forms, with BGM, OST and "trilha sonora" it is 107 / 17; P584 names Portal 2 beside two others, not as the only equal; the list in P968 comes from ChatGPT.
- Left out on purpose: the name "Pirates Ahoy" (no saved text has it) and the guess that the prison is where the pair wakes after dying (N126 tells it otherwise).

### Problems and blockers (second repair)
- The two addresses from check 2 (chess king and queen on twinfinite, the talk on blog.audiokinetic.com) could not be looked up again: no web search is allowed in a second repair and no page opens. They stand as "title only".
- Still not found: how king and queen, clockwork bull, burrower and Joy fight; places of most minigames; keys for crouch, slam and menu.
''')
open('/home/user/gmwork/checks/081-2.md','a',encoding='utf-8').write('''
## Repaired

Second repair, 2026-12-30. Every row was looked up in its source first; all other review numbers in the changed passages were tested too.

1. Mended (02, Chapter 1 and boss table). P42 names a film-like moment "at the very beginning", no attack; it is no longer a source for the fight.
2. Mended (02 overview, Chapter 3, boss table; 09-17; 12). King and queen stand as chess figures, "title only": the address could not be looked up again here. The small boss of the clock tower is told alike in 02 (Chapter 4 and row Clockwork bull) and 09-17.
3. Mended (02, 05 section 4, 12 section 5). N126 is the source, both orders are told; the old guess about waking in the prison is out.
4. Mended (05, step 11).
5. Mended (04, 05, 06, 07, 09, 10, 01, `images/index.md`). N22 now stands only for holes and the deep (07, 09-11), N454 only for the two Decks, N953 only for the price (09-19). P17 did not give up, it only feels lonely; the text says so.
6. Mended: "Pirates Ahoy" is out everywhere. The part is called "ships ahoy" (N420), the pirate part (P244 names a pirate ship).
7. Mended (03 section 5, 04 section 5, 07 section 4, 12 section 5). For the advertisements of the EA program there is one voice (N449), not "some".
8. Mended (`images/index.md`, `keep.txt`, 04 table of places).

Exact corrections: all 37 are in, four with other words. The torn ear: N43 and N82 name no ear, so N71, N293, N126 and N170 stand there. Music: the label now says which words were counted, with the wider count 107 and 17 beside it. The watch: picture 050 shows May with a dark case with lit blue figures, so it is named there too (023, 050 and 04 changed alike). "Pirates Ahoy": see 6. Small things: all done (P968 marked as a ChatGPT list, P598, P786, playing alone in 00, `keep.txt`). `gm check 081`: the form is complete. `gm quotes 081`: four lines, all looked at: three are titles known only from a search result, one quote has its right number N649 beside it.
''')
