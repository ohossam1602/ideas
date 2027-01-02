E=[
("01-gameplay.md","Apr 2025 and Feb 2026), one player calls it","Apr 2025 and Feb 2026); one player calls it"),
("05-story-and-characters.md",'In the old profile: contracts by anonymous clients. In a new profile: New Game+ without a story, and by players\' reports without working contracts (Jul 2024, Jan 2025); in the newest add-on calls from "the Archivist", who wants every piece of four private museums (Dec 2026) | patch notes |','In the old profile: contracts by anonymous clients; in the newest add-on calls from "the Archivist", who wants every piece of four private museums (Dec 2026). In a new profile: New Game+ without a story, and by players\' reports without working contracts | patch notes; reviews, Jul 2024 and Jan 2025 |'),
("12-sources.md",'"no / without / lack / missing / add / need / cannot" shortly before "save", "manual" before "save", "quick save", "save anywhere"; the same','no, without, lack, missing, add, need, cannot shortly before save; manual save; quick save; save anywhere; the same'),
]
for f,o,n in E:
    s=open(f,encoding='utf-8').read(); assert s.count(o)==1,(f,o)
    open(f,'w',encoding='utf-8',newline='\n').write(s.replace(o,n))
open('_work/notes.md','a',encoding='utf-8',newline='\n').write("""
### Second repair (2027-01-02)
- All 12 gaps of check round 2 mended, 34 exact corrections put in, the rest by hand. Every review named there was read whole or at the cited place. No web search used.
- Counted again: no manual or free save, 15 of 997 negative reviews: N61 N69 N184 N209 N369 N385 N530 N535 N555 N608 N680 N730 N747 N877 N889 (words in 12-sources.md).

## Problems and blockers
- No outside page could be opened on this computer: everything added in the second repair rests on saved pages, Steam texts and reviews.
- Evidence box of the last chapter: no source says where it stands; "at home" is marked as a guess in 02, section 10, task 26.
- Hard mode: chosen with a check box at the start of a new game (P444, N12); whether it can be changed later was not found in any review, page or patch note.
- Rating letters C and D: no source. The only low letter a player names is E (N107).
- "Bumper" (N807) and the disguise (N926, P866, patch 1.9): price of the first, skill of both and origin not found; that the bumper is the "new tool" of patch 1.8 is a guess.
- Vinny's car in 304: model and alarm not found (P945 only names it).
- Still missing because the fan wiki refuses programs: the official list of story tasks and jobs; furniture list and prices of the own house.
""")
open('/home/claude/gmwork/checks/058-2.md','a',encoding='utf-8',newline='\n').write("""
## Repaired

1. Beds: put right in 01, sections 6 and 17 (all eleven reviews for and three against looked up; right).
2. Rating letters: S!, B, D/C and E put right in 01, section 8, with the guide, P206, N107 and N330.
3. Last story steps: evidence box, its sale, `solazy`, wrong floor, dead spot in the garage and lost stolen car put into 01, 02 (section 10) and 05; the sold box also into 09, point 3. One correction to the report: no source says that the box stands "at home", so this is marked as a guess in 02 and left out of 05.
4. Bomb: loss of openly standing things and the black screen put into 02, section 1, and 05.
5. New Game+: broken contracts and add-ons, unreachable things, wrong day bars, three open streets and Hard mode put into 01, section 11; short notes in 00, 05 and 08.
6. Cars that come back: 01, section 10; 03, sections 4 and 9. In 02 not repeated.
7. Parking, towing, leaving on foot, things in the arms, stolen cars: 01, sections 6 and 10.
8. Windows: 01, section 4, and 09, point 7. N325 says "nearly impossible", not impossible, and P757 knows a trick (pull it to from outside and slip in); both are told so.
9. Reasons on the screen: 01, section 6, and 09, point 7, with the replay window.
10. Hitting somebody by hand: 01, section 1, with the other experience of N914; 08, point 11.
11. Industrial St: 302, 304 and 305 in 02, section 4; Vinny's car in the vehicle table (P103 took a car on the last mission but doesn't call it Vinny's).
12. Raven Hills: 02, section 5, also the safes with several dials.

Exact corrections: all 34 put in; seven of them then refined by hand. The figure for "no manual save" was still too low: N61 and N555 say it too, so 09 now has "at least 15", with the word list in 12.
Small things: power box and dead panels, pools, vanishing flat things, big things on the floor, bumper and disguise, return of the loot, Vinny's look and the notes section are in.
""")
