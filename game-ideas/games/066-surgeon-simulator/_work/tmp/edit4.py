src=open('/home/claude/gmwork/games/066-surgeon-simulator/_work/tmp/edit1.py',encoding='utf-8').read()
exec(src.split("ed('00-overview.md'")[0])
ed('00-overview.md',[('it had Nigel saying "Oops" when he failed','it had Nigel saying "Oops" while cutting')])
ed('01-gameplay.md',[("It sticks under the bed rail,","It sticks under the rail of the tool table,"),("put it in, close the hole with the beam |","put it in, close the hole with the beam (N158) |")])
ed('02-content.md',[('sign "Townsvilleland, TX"','place name "Townsvilleland, TX" (051, 053) or "Barnardshire" (048)'),("at the end the beam must close the hole.\n","at the end the beam must close the hole (N158).\n")])
ed('05-story-and-characters.md',[("players missed that voice later (N81)","one player missed that voice later (N81)"),
 ("the invented English county of Barnardshire (P39, P156, picture 048)","the invented English county of Barnardshire (P39, P156, picture 048; the maker's news of 2017-01-20 writes Banardshire)")])
n=open(B+'_work/notes.md',encoding='utf-8').read()
o="- All 12 allowed web searches were used; they give titles and addresses only."
assert n.count(o)==1
n=n.replace(o,o+" The first repair used 3 more: iPad version (out 12/13 March 2014, called Surgeon Simulator Touch), BAFTA 2014 (Papers, Please won strategy and simulation; no title names this game), achievement list (exophase.com, not opened).")
o="names of the alien organs, the second"
assert n.count(o)==1
n=n.replace(o,"names of five of the six alien organs (one is Robbaloraz, P31), the second")
n=n.rstrip('\n')+"""
- Still open after the first repair: what the cassette "Nigel's Research" (picture 012) shows; the end of the story (only P901 names credits; P441 is a joke); what the three achievements named by P62 ask for.
- Sources differ on the starting hand: 17 reviews left, 3 right (numbers in 12-sources.md).

## First repair (2027-01-01)
All 13 gaps of checks/066-1.md looked up and mended, also points 2b and 2c of LOCAL.md. Found besides: the diploma comes after the first space operation (P251), not after all; 2024 has 80% (79.52), not 79; three missing marks (P316 A, P583 A, P607 M) added to tags.txt and counts.md; new point 09-22 (settings).
"""
open(B+'_work/notes.md','w',encoding='utf-8',newline='\n').write(n)
R='/home/claude/gmwork/checks/066-1.md'
r=open(R,encoding='utf-8').read().rstrip('\n')
assert '## Repaired' not in r
r+="""

## Repaired

Every gap was looked up again in the whole reviews, the news, the store file and the enlarged pictures. All 23 exact corrections were right and are in.

1. Trisha's note: read enlarged ("liver" fits), quoted whole in 05, meal row taken out, role marked as a guess, secretary and Trisha kept apart in 01; cassette "Nigel's Research" in 02, 05, 12 and index 012, its content "not found".
2. Robbaloraz (P31) and achievements after video makers in 02; 12 now says one name of six.
3. Heavy: closing the hole, bursting heart, stuck hearts and the thrown-away device in 01 and 02 (N158, P449, N800, P1052).
4. Trump: own table "The bill" in 02 with rule, reckoning, both pictures, tries and the patch; 14 reviews that curse the task counted and listed. Picture 053 does not fit the reckoning by itself (110 ml left at 756,117 dollars), so it is told as a run that lost blood without money (guess).
5. Achievements: three tasks for each operation, 60 of 123 as own reckoning; three names from P62 (translated) and the eye task with 1.3% added. P62's second name is "Potion of effectiveness?" word for word.
6. Height by quick clicking in 01 and 07; starting hand counted: 17 reviews left, 3 right (P190 too), in 01, 07 and 12.
7. Corridor and space rules added in 01; also the lost kidney tool (N220).
8. Gullet at both ends and its trap, laser for teeth, spoon and pen pot for eyes, 1 ml/s after the needle, all in 01 and 02; also a loose end in the way of the heart (N708).
9. 03: shares now called a rough picture with the reasons. Looked for the same use elsewhere: none.
10. 05 "End" marked as a joke of one review; 03 "End" too. Found besides: the diploma comes after the first space operation (P251), mended in 03 and 05.
11. 00: Touch version, PlayStation 5 and two hands, PlayStation VR, price and announcement of Experience Reality, tools of Meet The Medic, Mac and Linux state, BAFTA, three months, system needs; 09-13 and 04 too. The iPad date rests on search titles only and says so.
12. I am Bread 26 and Operation 8 recounted: right, numbers in 12; music 4 in 06, 09-21 and 12. VR: none of the 63 marked ones before 2016; N8 (2013) named as an early wish. P607 added (together 9); two marks were missing for achievements (P316, P583: now 18).
13. 04, index 014 and 035 mended (035 is the rail of the tool table); more of the kind found and mended: index 018, 032, 033, "players argue" and "players missed that voice" in 05 (one player each), the mood of the Heavy and the Medic. New point 09-22 on settings (7 bad, 2 good reviews, numbers given); 11 now points to it.

Small things: yearly shares rounded in 00 and 09 (2023 stays 82, 2024 becomes 80); result card and letter quoted in 05; floppy disk of the controls in 02 and 07; cloud saving P373 in 03 and 07 (five others against it, not six: N318 N742 N971 P142 P1039); index 032; freeze of P996 in 09-13; 123 and 122 in 02.
Points 2b and 2c: 01 has a new part "What the game does not have" and the rule that no clock ends an operation; players' own key rows in 07 (P952, P789); 05 lists what was looked for under section 7 and not found. The first 15 minutes, animation, technical quality and dated look were already there.
"""
open(R,'w',encoding='utf-8',newline='\n').write(r)
