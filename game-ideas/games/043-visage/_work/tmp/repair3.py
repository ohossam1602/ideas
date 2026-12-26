import io
def add(f, anchor, why):
    t = io.open(f, encoding='utf-8', newline='').read()
    if t.count(anchor) != 1:
        print('NOT APPLIED', t.count(anchor), f, anchor[:60]); return
    io.open(f, 'w', encoding='utf-8', newline='').write(t.replace(anchor, anchor + '\n' + why))
    print('ok', f)
add('08-what-players-liked.md', '**How often:** 32 of 997 mention performance (keyword count).',
    '**Why:** weak machines run it too, even on high effects (P97, translated from Chinese); and players want it in their own language: early reviewers asked for Chinese (P57, P58, P71).')
f = '09-what-players-disliked.md'
add(f, '**How often:** a small number, but with strong words, and many jokes by fans.',
    '**Why:** real life interrupts, and in a single-player game people expect Esc to stop everything (N388); here the game runs on and you can die in the menu (N740).')
add(f, '**How often:** about 30 of 995.',
    '**Why:** who gets stuck or stops early feels he paid the full price for very little (N29, after 1.3 hours; N40, in Early Access: two or three hours of play).')
add(f, '**How often:** about 20 of the first 110 negative reviews; about 10 later ones on virtual reality; the missing repairs are named until today.',
    '**Why:** people paid ahead, as backers or in Early Access, for things that did not come (N368), and faults that block the start are still reported years later (N983).')
add(f, '**How often:** some in each portion, mostly fans.',
    '**Why:** it breaks the sense of being there (P604), and the tools that float in front of you catch on things in narrow places and get left behind (N552).')
add(f, '**How often:** about 5 to 10 per hundred early reviews, less later.',
    '**Why:** players who know the older horror games recognise them: one fan traces the tricks to Layers of Fear, Amnesia and Outlast (P373, translated), others find it full of cliches (N46, N89).')
p = r'D:\Omar Games\checks\043-1.md'
t = io.open(p, encoding='utf-8', newline='').read()
old = '`gm check 043`: passes, no US price lines named.'
new = '`gm check 043`: passes, no US price lines named. A rule new in the tool (a reason at every point) named 08 point 15 and 09 points 12 to 16; a "Why" line from the reviews was added to each.'
if t.count(old) == 1:
    io.open(p, 'w', encoding='utf-8', newline='').write(t.replace(old, new))
    print('ok report')
else:
    print('REPORT NOT APPLIED')
