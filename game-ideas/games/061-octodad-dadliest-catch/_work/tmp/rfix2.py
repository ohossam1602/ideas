def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        c=t.count(a)
        if c!=1: print('!!',f,c,a[:80]); continue
        t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t); print(f,'ok')
ed('09-what-players-disliked.md',[
("Reviews in other languages are translated by us and marked.\n",
 "Reviews in other languages are translated by us and marked. Numbers such as N22 or P289 are single reviews (N = one of the 575, P = one of the 1,000 positive ones).\n"),
("- **What the makers did:** a large rebuild",
 "- **The real finale** belongs here: chapter 11 is a chase over burning tables, then a walk over beams that break, then thrown knives while fish lanterns must be put on fountains. \"The last level is a STUPIDLY long chase on a small narrow path with DEATH behind you and to the sides.\" (N22, two days after release) After the rebuild one player still needed an hour for the rafters alone (N174, 2015), another fifteen tries too many because the tentacle took everything but the lanterns (N93, June 2014). Positive reviews say it as well: \"LAST LEVEL IS INSANLY HARD\" (P57), and P694 names the last boss. The other side: a player writing in Chinese calls the last fight not hard but exciting, a race through fire (translated, P329), and one wished for \"a harder ending\" (P878).\n- **What the makers did:** a large rebuild"),
("""### 13. The ending: one button and a cut-scene

- **What exactly:** in the shark tank one presses the same button for minutes; the last conflict is solved in a talk.
- **How often:** a handful of 575 (from reading, not counted exactly).
- **Quote:** "an entire level dedicated to slowly pushing" one button (Steam, 1); a Russian player calls it one-button swimming (translated, 29). Others see a meaning in it: free in the water, he gives that up for his family (positive review, 90).
- **Reason:** underwater the best part of the game, the legs, is switched off.
- **For a new game:** the finale must use everything the player has learned, and be funny.""",
"""### 13. The shark swim: one button

- **What exactly:** in chapter 9 of 11, Shark Naked, one presses the same button for minutes to get away from the shark. This is not the ending: two chapters follow. What players say against the real finale stands under point 4.
- **How often:** 2 of 575 in clear words (N37, N152) and 2 of the 1,000 positive ones (P238, P289; P289 loosely calls this part "the ending"). One critic names it too: "press one button repeatedly for at least 5 minutes" (Stevivor).
- **Quote:** "an entire level dedicated to slowly pushing" one button (N37, 1). A player writing in Chinese had hoped to feel the difference between land and water and was very disappointed that one only presses a button to get through (translated, P238, 6). A Russian player calls it one-button swimming, without blame (translated, P862, 29). Others see a meaning in it: free in the water, he gives that up for his family (positive review P342, 90).
- **Reason:** underwater the best part of the game, the legs, is switched off and nothing takes its place. The makers wanted it "as simple as possible", as a contrast to the flailing on land, but came to it late. They say themselves: "the swimming section was not the big impactful moment we hoped it would be" (post-mortem, part 3).
- **For a new game:** a new place needs its own way to move that is as much fun as the old one. One button carries ten seconds, not five minutes (our judgement)."""),
("- **What exactly:** holding buttons and dragging for hours.\n- **How often:** 3 of 575 and 3 of 1,000, but a clear reason to stop.\n- **Quote:** \"Cute for a few minutes, but then it started to hurt my hand\".",
 "- **What exactly:** hand, wrist or fingers hurt from steering.\n- **How often:** 4 of 575 (N119, N179, N198, N217) and 3 of 1,000 (P487 in loose words, P492, P916).\n- **Quote:** \"Cute for a few minutes, but then it started to hurt my hand\" (N198).\n- **Reason:** every step is hand work. Three of the seven name the mouse: \"there too much mouse work, it makes my hand hurt\" (N217; also N179, P487); another names \"how much effort you had to put in to do some of the actions\" (P492). Nobody names the triggers of a pad or a length of time; that holding a button down adds to it is our guess."),
("- **What exactly:** legs wrap round furniture, the body wedges into a corner, only a restart helps.",
 "- **What exactly:** legs wrap round furniture, the body wedges into a corner, only a restart helps. (A Steam guide names a button, B on its pad, that lets him lie down flat; whether that frees a caught leg was not found.)"),
("| A fairer way to share the limbs between two people (both arms, both legs) | one review |",
 "| A fairer way to share the limbs between two people (both arms, both legs) | one review (P674); three others report that one can choose who works which limb (P66, P622, P698), so the wish may be a setting that player did not find |"),
("""| 14 Oct 2014 | first version of the Shorts update | could delete saved games; taken back the same day, corrected version followed |
| 12 Mar 2014 | late levels rebuilt (stealth parts replaced) | no complaint about it was found in the reviews read; the patch note says most original paths still exist for speed runs |
| Oct 2014 | 8x and 16x smoothing removed from the menu | can only be set in a file (PCGamingWiki) |
| 2015 | phone version | weather effects in the late levels slow down even an iPad Air 2 (148Apps) |
| Jan 2020 | 64-bit version for the Mac (14 Jan, corrected on 31 Jan) | before it the game could not run on the newest Mac system (guess from the patch texts) |
""",
"""| 12 Mar 2014 | late levels rebuilt (stealth parts replaced) | worse only for people who play against the clock: the makers got "a lot of requests to host the original levels" (post-mortem, part 2), although most old paths still exist (patch note). No complaint about it was found in the reviews read |
| 14 Oct 2014 | first version of the Shorts update | could delete saved games; taken back the same day, corrected version followed |
| 14 Oct 2014 | 8x and 16x smoothing removed from the menu | can only be set in a file; the reason given is that it was buggy on many graphics cards (patch note) |
| 29 Oct 2015 | phone version | weather effects in the late levels slow down even an iPad Air 2 (148Apps) |

An update that mended something late: the 64-bit version for the Mac came only in January 2020 (14 Jan, corrected on 31 Jan); before it the game could not run on the newest Mac system (guess from the patch texts).
"""),
("3. **The first hour:** a quarter of the negative reviews were written after less than one hour of play, many of them with a mouse (guess).",
 "3. **The first hour:** a quarter of the negative reviews (141 of 575) were written after less than one hour of play. Few say what they steered with: 5 name the mouse or a track pad, 2 a pad (word count)."),
])
