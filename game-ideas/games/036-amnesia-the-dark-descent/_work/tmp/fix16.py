import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
rep('07-controls-and-interface.md', "| Mouse feels heavy or drunk when sanity is low (on purpose) | N710 |",
    '| Mouse input feels "drunk and imprecise" and still sluggish at top sensitivity | N710 (2021) |')
rep('07-controls-and-interface.md', "that weak walls and windows can be smashed (needed late, N725)",
    "that some things can be broken by jerking them back and forth (needed late in the game, N725)")
rep('07-controls-and-interface.md', "Players complain that the side story is hidden here (P625, P685).",
    "Players say the side story is hard to find here (P625, P685).")
