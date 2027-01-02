import runpy,sys,io,contextlib
sys.argv=['x']
with contextlib.redirect_stdout(io.StringIO()): R=runpy.run_path('/home/user/gmwork/games/038-p-t-silent-hills/_work/tmp/chk2_rows.py')['R']
H='''GAPS: 11

Game 038, P.T. (Silent Hills), round 2, checked 2027-01-02 against the saved material only (no website can be opened here; no WebSearch used). Read whole: all 13 files, `images/index.md`, the 46 Metacritic reviews, both forum threads, the player blog, the port's rule files, the walkthroughs and most of the press pages. `gm check 038`: form complete, 92 pictures, 85 addresses. `gm quotes 038`: 144 quotes, one open (07 options text; it stands in pictures 069 and 071). Right game; title, year, maker and main numbers agree with Wikipedia, Metacritic and RAWG.

All eleven gaps of round 1 are really mended (table below). The eleven gaps here are new. **Each of them can be closed by the rows under "Exact corrections"**; nothing has to be researched again. Several would mislead a designer about a rule (1, 2, 5, 7), and 3 gives nine wrong figures, so this is no PASS yet.

## Gaps

1. **The best known trap of the game is missing: 01 sections 3, 5 and 7; 02 section 3; 05 section 2.** The manual quotes the radio's "Look behind you" three times but never says what happens when the player obeys: Lisa catches them. AV Club (2024-08-06) builds its article on it, TV Tropes has it "On the seventh and eighth loops", the Polish critic of ppe.pl obeyed and died. 01 section 3 even says "Nothing" for loop 7. Also left out: GamesRadar (guide, page 3; only 02 has it) and Game Informer (2020-10-14) say that waiting too long in one place gets you caught. 01 gives only the port's rule, without the other reports. ppe.pl's third or fourth death also speaks against "she kills only once in a session".
2. **The photo task starts a loop earlier than the manual says: 01 sections 1, 3, 5; 02 section 3; 00 "Counting the loops".** In the port, loops 7 and 8 are one map (f050, pass 1 and 2). The photo is marked and the task active in pass 1 already (floor_level.cpp: `Activate(XMark)` for every f050; archive.cpp: the X photo "appears in loop 7"; walkthrough.py, xmark_browser_boundaries), and the way on depends only on the gouged photo. So whoever presses X in loop 7 skips loop 8. This explains why Prima and silenthillmemories.net have the photo right after the bathroom. Prima's "15" is also not our 15: it counts the start room as its loop 14.
3. **10-similar-games.md: nine figures given as "manual 043 / 044 / 048" are not what those manuals say.** Visage: dread 62 % (043 says 47 %), house 31 % (26 %), no direction 51 % (49 %), bored 27 % (35 %); "first chapter" is Lucy's chapter. MADiSON: frightening 49 % (about 650 of 992, two of three), missing clues "half" (37 %; 54 % only with those who call the puzzles dull), loud shocks 23 % (28 %); "two people in Argentina" (one lives in the Dominican Republic). POOLS: tension 46 % (72 %), "I only walk" 40 % of 301 (35 % of 327).
4. **Kojima's words wrong in 05 section 7 and 01 section 14.** "'Hills' because every person has his own fears (GAME Watch)": the page says only that the fear is plural too; a personal Silent Hill for everyone is a fan's theory (Kotaku, 2014-08-14). "Short episodes ... since horror wears out over a long game (Japanese Wikipedia)": the page says that a big-budget game must hold so much that the horror collapses, and that a second season would follow only if people liked the first. "For Kojima that was the best result": he said that he was satisfied.
5. **02 section 8, "Lost lines": an extra of the PC port told as part of P.T.** "Your son", "Send him to heaven" and "Murderer!" do not play "when you wait long near the radio". The port plays them only in its own Game+ from the third finish on (pc_settings.cpp, "(Game+ 3)"). In the original they are unheard data; GamesRadar (hidden files) quotes the Murderer line as cut.
6. **02 section 10: "what the riddles ask was not found in the port files read".** It stands in the saved pc_settings.cpp under the riddles' own names (museum_riddle_listen, _message, _sit_tight): "Okay, listen up, and don't you move ...", sixty seconds to go, a message for Radio Land. That reads like a cut clue for standing still.
7. **01 section 6, the spoken word: the other side is missing.** A forum player finished and "never spoke" (AVForums, August 2014, #102 and #103), another names a way without a microphone (#122), and Prima could not confirm that a voice is needed. Where sources disagree, both belong in.
8. **02 section 11: "Lisa as a decoy" in Metal Gear Solid V.** GamesRadar, a source of this manual, says that the decoy was only shown in 2014 and is not in the finished game. Its page also names the child's closing speech on a radio and the creak of the lamp, which the manual misses.
9. **The ending's texts and the shop text are missing: 02 section 3; 10, "What P.T. has".** The names fill the screen one by one before the title, then come white screens with the staff and a note that the teaser does not show the final game (multiplayer.it; Polygon, 2014-12-22; the blog; TV Tropes). The shop text dared "Be the first in the world to find out" and warned people with a heart condition (Metacritic, TV Tropes). For a secret advert both matter; 10 says only "not even in the shop".
10. **05 section 3: "Whose child is it?" is marked "own reading, guess"**, but TV Tropes, cited in the same table, gives the answer (the boss's child). Two fan readings on the saved Wikipedia page are missing: the radio as the culprit, and the game as a picture of Kojima's quarrel with Konami.
11. **Players told wrongly or not at all: 08 point 6; 09 points 4, 13, 17; 03 section 5.** 08-6: "the others say weapons would kill the fear": one player says so (#143, #147), another says the opposite (#144). 09-4: the player whose door "won't open" had written two days before that the "gouge it out" picture "won't work for me" (#163): the best proof that the unnamed X stops people, and the player gave up. 09-17: no player's voice on cheap shocks, though the blog was "disappointed by the reliance on jump scares later on". 03: three posts, not two, would pay.

## The gaps of round 1

| No. | Tested against | State |
|---|---|---|
| 1 Lisa's loops, states, picture 080 | floor_level.cpp, game_objects.cpp, picture 080 | mended |
| 2 false Game Informer source in 06 | AV Club page | mended |
| 3 "some feel sick" in 01 | search in all files | gone |
| 4 "needed again later", "easy" | test routes, walkthroughs | mended |
| 5 index lines 046, 051, 066, 080 | pictures, script page | mended |
| 6 and 7 Polygon's words | Polygon, 2014-10-03 | mended |
| 8 reviewer's name in 12 | 12-sources.md | gone |
| 9 six sources | Kill Screen, NME, BFI, Game Informer, Kotaku, tables | mended |
| 10 points without a reason | 08 and 09 read whole | mended |
| 11 long poem quote | 01 section 6 | mended |

## Ten facts (gm facts)

| File | Fact | Source looked at | Right or wrong |
|---|---|---|---|
| 00 | Out on 12 August 2014, in Japan on 14 August | Japanese Wikipedia (release table) | right |
| 02 section 1 | Four persons and creatures are seen, plus bag and fridge | script page, pc_settings.cpp (museum models) | right |
| 02 section 10 | Headless body in a white dress in the bathtub, 2019 | Digital Trends; picture 041 | right |
| 03 section 2 | HELL is the first riddle solved by thinking | walkthroughs, 01 section 6 | right (a judgement) |
| 04 section 8 | Glow round lamps and lens ghosts in 012 and 050 | both pictures; pc_settings.cpp | right |
| 05 section 3 | 204863 is Kojima's birthday with two digits swapped | TV Tropes; silenthillmemories.net | right |
| 06 section 2 | Maze track 4:52, loops from second 42 | archive.cpp: 292.5 s, from 42.5 | right |
| 06 section 3 | Soft chime 3 seconds after a solution | nazo.cpp; caption "A soft chime: puzzle solved" | right |
| 10 OD | Trailer "Knock", September 2025, reminded critics of P.T. | Wikipedia, OD | right |
| 10 table | Layers of Fear came to phones as "Solitude" | manual 044, file 10 | right |

Wrong facts came from further reading, not from this sample: gaps 1 to 8.

## Fifteen pictures (gm sample)

| File | Right game | Sharp | Described correctly |
|---|---|---|---|
| 004 trailer, paper bag | yes | yes (680 px) | yes |
| 007 first room, neon tube | yes | yes | yes |
| 018 phone cabinet, PC port | yes | yes | yes |
| 021 second corridor to the exit | yes | yes (980 px) | yes |
| 022 second corridor, look back | yes | yes (620 px) | yes |
| 028 radio cabinet, half red | yes | yes | yes |
| 030 exit door closed | yes | yes (620 px) | yes |
| 034 bathroom door ajar | yes | yes | yes |
| 036 locked in, bathroom door | yes | yes | yes |
| 049 red foyer behind dark corridor | yes | yes | yes |
| 069 six places of photo pieces | yes | yes | yes |
| 076 Lisa outside the window | yes | yes | yes |
| 084 Lisa's texture, front and back | yes | yes | yes |
| 087 ending street | yes | yes | yes |
| 092 foyer, PC port, 219 pictures per second | yes | yes | yes |

Eighteen more were looked at on two sheets (006, 012, 020, 033, 040, 041, 042, 046, 047, 050, 051, 066, 068, 071, 075, 077, 079, 080): all fit their lines.

## Five cited reviews and the "how often" figures

| Where | Words | Found |
|---|---|---|
| 08-8 | "This game actually made me three other people ..." (9/10, August 2014) | right |
| 08-10 | "It introduces a new concept of horror ..." (7/10, April 2015) | right |
| 09-7 | "the encounters lost their scare after a few times" (7/10, August 2014) | right |
| 09-9 | "... just this concept recycled over and over" (9/10, April 2015) | right |
| 09-10 | the repaired console, own translation (10/10, February 2024, Spanish) | right |

Counted again in the 46 reviews: picture 16 (right), sound 9 (right; a tenth only names headphones), free 3 (right), stopped or restarted from fear 3 (right), cancelled game or publisher 11 (right), last riddle 7 (right). Steam mentions: MADiSON 41 (right), Visage 222 (I get 227 to 233, depending on the word list).

## Exact corrections

Each old text stands exactly once in its file (tested by program); no row holds another stroke than the three that part it. In file 02 the loop column of "Lost lines" keeps its 7.

'''
S='''
## Small things

- Closed by rows above: Lisa's radius in the bathroom, the three places left out in loop 11, "loop 7 and after" in 06, the muddled line on nine places in 02 section 9, which lines flash with the photo pieces, "warm-white 5000 K", the radio also in loop 8, Lisa sent after whoever leaves the house by a hack.
- TV Tropes notes that the loading sign recalls the old games' Halo of the Sun and that the options screen looks like that of Metal Gear Solid V: Ground Zeroes. 07 names neither.
- AV Club: while she whispers, Lisa can be seen behind you in the bathroom mirror. 01 has the mirror place, but not this way to find her.
- Players whose gender nobody knows are "he" in several places (01, 06, 09). A neutral word would be safer.
'''
with open('/home/user/gmwork/checks/038-2.md','w',encoding='utf-8') as f:
    f.write(H)
    f.write('| FILE | old text | new text | source |\n|---|---|---|---|\n')
    for a,o,n,s in R: f.write(f'| {a} | {o} | {n} | {s} |\n')
    f.write(S)
