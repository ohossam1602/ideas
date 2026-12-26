import sys, re
def add(fn, point, why):
    s = open(fn, encoding='utf-8').read()
    m = re.search(r'^### %d\. .*$' % point, s, re.M)
    if not m: sys.exit("no point %d in %s" % (point, fn))
    start = m.end()
    n = re.search(r'^## |^### ', s[start:], re.M)
    end = start + n.start() if n else len(s)
    block = s[start:end]
    if '**Why:**' in block: sys.exit("already %d %s" % (point, fn))
    h = re.search(r'^- \*\*How often:\*\*.*$', block, re.M)
    if not h: sys.exit("no how often %d %s" % (point, fn))
    block = block[:h.end()] + "\n- **Why:** " + why + block[h.end():]
    s = s[:start] + block + s[end:]
    open(fn, 'w', encoding='utf-8', newline='\n').write(s)
    print("ok", fn, point)
add('08-what-players-liked.md', 15, "enemies are few, puzzles easy, and a scene that beats the player gets gentler: after a first death it is easier, after a second it can be skipped (a Japanese player's account, translated, P124). Nobody needs a skill to reach the end.")
b = '09-what-players-disliked.md'
add(b, 11, "the meter and the penalties turn fear into a rule to manage (\"you basically try to manage your characters fear\", N187), and looking, darkness and hiding all cost sanity (N323).")
add(b, 12, "the game is played close to black and the brightness is set once, so screens and rooms that differ lose the picture (guess).")
add(b, 13, "the fear of running short turns every corner into a duty that crowds out the horror (N488); a full pocket at the end shows the fear was not needed (N258; our reading, guess).")
add(b, 14, "one castle in a narrow range of stone and brown, and after a couple of hours the first wonder wears off, \"no matter how atmospheric it was to start\" (N309).")
add(b, 15, "the descriptions bring disgust, not fear, and repeat what the story had already told: \"it felt gratuitous and unnecessary\" (N460).")
