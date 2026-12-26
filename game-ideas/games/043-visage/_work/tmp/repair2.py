import io
ROOT = r'D:\Omar Games\games\043-visage'
EDITS = {}
def e(f, old, new):
    EDITS.setdefault(f, []).append((old, new))

F = '00-overview.md'
e(F, r'''4. You cannot fight or hide; you can only look, listen, keep the light on and walk away, and a ghost that hunts you kills you if it catches you (a few scripted catches only carry you on).''',
     r'''4. You cannot fight and can seldom hide; mostly you look, listen, keep the light on and walk away, and a ghost that hunts you kills you if it catches you (by one player's account many scripted catches only carry you on).''')

F = '01-gameplay.md'
e(F, r'''| Hide or fight | Not possible: no lockers, no weapons (AG, N819) |''',
     r'''| Hide or fight | No weapons and no lockers (AG, N819); hiding works only in a few spots (see 7, rule 5) |''')
e(F, r'''shutting it on George in the study makes him vanish (SR, Guide C),''',
     r'''shutting it on George in the study makes him vanish (SR, Guide C, though a comment under that guide says George walked through it),''')
e(F, r'''Exception: in some scripted encounters they "catch and supposedly kill you" only to move you to the next place (P250).''',
     r'''Exception: in scripted encounters, "numerous" by one player's count, they "catch and supposedly kill you" only to move you to the next place (P250).''')
e(F, r'''5. **No hiding places:** you do not dive into lockers or under beds (AG; also N284, N819).''',
     r'''5. **Hiding hardly counts:** there are no lockers or beds to dive into (AG), and N284 and N819 say you cannot hide. Yet N913 describes stealth sections where you hide and sneak, P245 calls stealth a very small part next to the chases (translated from Chinese), and a comment under the floor-plan guide names a room in Lucy's chapter where you can hide and sneak while the lights go off.''')
e(F, r'''cries standing still with her back to you, looks round corners, asks for tea, stabs you if you anger her or turn away (N966, comment in Guide C)''',
     r'''cries standing still, leans round a corner and ducks away (N227), asks for tea, stabs you if you anger her or turn away (N966, comment in Guide C)''')
e(F, r'''neighbour Rose says nobody has seen you for three weeks''', r'''neighbour Rose says she has not seen you for about three weeks''')
e(F, r'''| Do doors stop a hunting ghost? | George in the study, yes (SR, Guide C); Lucy, yes from a lit room (P569); never, they warp through (N912) |''',
     r'''| Do doors stop a hunting ghost? | George in the study, yes (SR, Guide C) or no (comment under Guide C); Lucy, yes from a lit room (P569); never, they warp through (N912) |''')
e(F, r'''| Is a catch always death? | yes (Wikipedia, JDR); some scripted catches only move you on (P250) |''',
     r'''| Is a catch always death? | yes (Wikipedia, JDR); no, "numerous" scripted catches only move you on (P250) |
| Can you hide? | no (N284, N819; AG: no lockers or beds); in a few stealth spots, yes (N913, P245, comment under the floor-plan guide) |''')

F = '03-progression-and-economy.md'
e(F, r'''5. Aim for one of two players finishing the first chapter; Visage gets one of five.''',
     r'''5. Aim for one of two players finishing a first chapter. In Visage one of five finished Lucy's chapter, and at least 22% finished some chapter (if, as PGT says, tapes need a finished chapter).''')

F = '05-story-and-characters.md'
e(F, r'''why nobody has seen him for three weeks''', r'''why she has not seen him for about three weeks''')

F = '08-what-players-liked.md'
e(F, r'''**How often:** about 115 of 997 use a word for lamp, candle or lighter, not all with praise (our word count over all languages).''',
     r'''**How often:** 101 to 117 of 997 use a word for lamp, candle or lighter, not all with praise (our word count over all languages; the higher figure also counts the bare Chinese character for lamp, which hits lighthouse and camera flash too).''')
e(F, r'''**Why:** no weapons, no hiding place, death at once,''', r'''**Why:** no weapons, hardly anywhere to hide, death at once,''')

F = '09-what-players-disliked.md'
e(F, r'''**Why:** no health, no hiding, sometimes no warning;''', r'''**Why:** no health, hardly any hiding, sometimes no warning;''')

F = '10-similar-games.md'
e(F, r'''share of positive reviews on the store page, all games measured the same way on 2026-12-25. Visage: 85% of 4,107.''',
     r'''share of positive reviews on the store page, read 2026-12-25. Not all measured the same way: it is the figure for English reviews, except for Song of Horror, Infliction and Luto (all languages). Visage: 85% of 4,107 (English).''')

F = '11-how-ours-could-be-better.md'
e(F, r'''the radio at seven, a window opened each morning, a table laid for four.''',
     r'''the plants watered on Sunday, a coat on the second hook, the newspaper left by the armchair.''')

F = '12-sources.md'
e(F, r'''- Whether ghosts react to noise or crouching (reviews, guides, press).''',
     r'''- Whether ghosts react to noise, or whether crouching hides you from any ghost but the hospital crowd (reviews, guides, press).''')

bad = 0
for f, lst in EDITS.items():
    p = ROOT + '\\' + f
    t = io.open(p, encoding='utf-8', newline='').read()
    for old, new in lst:
        c = t.count(old)
        if c == 1:
            t = t.replace(old, new)
        else:
            bad += 1
            print('NOT APPLIED (%d hits) %s :: %s' % (c, f, old[:100]))
    io.open(p, 'w', encoding='utf-8', newline='').write(t)
print('files', len(EDITS), 'failed', bad)

p = r'D:\Omar Games\checks\043-1.md'
t = io.open(p, encoding='utf-8', newline='').read()
def r(old, new):
    global t
    if t.count(old) == 1:
        t = t.replace(old, new)
    else:
        print('REPORT NOT APPLIED :: ' + old[:80])
r('"L Stand up" is there).', '"L Stand up" is there). 04 "8": "with wave lines" became "grainy", as 075 shows no wave lines.')
r('rows added to 01 "17", the line in 00 adjusted.', 'rows added to 01 "17" (also "Can you hide?"), with the contrary sources (a guide comment on George and doors, stealth spots: N913, P245); P250\'s "numerous" kept; 00, 01 "1", 08, 09 and 12 "10" adjusted.')
r('(Screen Rant words it wider; added to 12 "11").', '(Screen Rant words it wider; added to 12 "11"). 03 "8" item 5 had the same inference and is corrected.')
r('14. Own recount: about 115 of 997 (101 without the bare Chinese character for lamp, 117 with it). 08 "11" corrected.',
  '14. Own recount: 101 to 117 of 997 (without and with the bare Chinese character for lamp). 08 "11" now gives that range.')
r('11 fresh idea 5).', '11 fresh idea 5). Also mended on the way: 10 table note (two review bases), Rose\'s "nobody" wording (01, 05), the unsupported "with her back to you" for Dolores cut (01 "7").')
io.open(p, 'w', encoding='utf-8', newline='').write(t)
