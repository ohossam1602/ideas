import io, os, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
E = [
 ('00-overview.md', "Whether these figures already count is the owner's call.", "Whether they count is the owner's call."),
 ('07-controls-and-interface.md', 'not found (Steam reviews; PCGamingWiki has no page on the game).', 'not found (Steam reviews; no page at PCGamingWiki).'),
 ('09-what-players-disliked.md', 'six reviews complain about it,', 'six reviews of 394 with text complain about it,'),
 ('09-what-players-disliked.md', 'GameGrin, MKAU Gaming twice).', 'GameGrin and both MKAU Gaming reviews).'),
 ('02-content.md', 'Only 29.1% have the tenth day (', 'Only 29.1% have the achievement for the tenth day ('),
 ('images/index.md', "Staff and clients are built alike; only the sign overhead (full name and thumb, against a pet's name and a green animal) tells them apart at once |",
  "The sign overhead tells a worker from a client (full name and thumb, against a pet's name and a green animal); from the front the grey shirt alone would not, so a uniform should read from every side |"),
]
for f, a, b in E:
    p = os.path.join(BASE, f)
    t = io.open(p, encoding='utf-8', newline='').read()
    if t.count(a) != 1:
        print('PROBLEM', f, t.count(a), a[:80]); continue
    io.open(p, 'w', encoding='utf-8', newline='').write(t.replace(a, b))
    print('ok', f)
