import io, os, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
REP = r'D:\Omar Games\checks\027-1.md'
E = [
 ('00-overview.md', "and a short T-shirt that leaves the stomach bare (`images/079", "and a short top that shows a strip of waist behind the door glass (`images/079"),
 ('00-overview.md', 'clients in clothes that cover stomach, shoulders and knees.', 'clients in clothes that cover waist, shoulders and knees.'),
 ('04-art-and-look.md', "and a short T-shirt that leaves the stomach bare (`079-clients-pug-fish-box.jpg`). For ours: clothes that cover stomach,",
  "and a short top that shows a strip of waist behind the door glass (`079-clients-pug-fish-box.jpg`). For ours: clothes that cover waist,"),
 ('05-story-and-characters.md', 'a top that leaves the stomach bare (', 'a short top that shows a strip of waist ('),
 ('09-what-players-disliked.md', "two money faults in the player's favour closed (wages were not taken after a skipped day, one animal could pay twice)",
  'two money faults closed: one animal could pay twice, and wages are now "correctly deducted" after a skipped day (so probably not taken before: guess)'),
 ('03-progression-and-economy.md', 'nothing matters in free play, "the challenge is gone"', 'nothing matters in the sandbox, "the challenge is gone"'),
 ('10-similar-games.md', '| 59% of 44 | $2.99 |', '| 59% of 44 | $4.99 |'),
 ('10-similar-games.md', 'in eight languages according to the store; $2.99.', 'in eight languages according to the store; $4.99.'),
 ('12-sources.md', '| https://store.steampowered.com/app/4257660/ | Puppy Park |',
  '| https://store.steampowered.com/app/2819600/ , https://store.steampowered.com/app/4257660/ (its demo; the address showed the same page), https://store.steampowered.com/api/appdetails?appids=2819600&cc=us | Puppy Park; its US price from Steam\'s interface |'),
 ('12-sources.md', 'Opened by mistake, other games: Steam 1036890, 1817690, 2819600.', 'Opened by mistake, other games: Steam 1036890, 1817690.'),
 (REP, '6. Done. `09` patch row: both money faults favoured the player (patch 1.0.3).',
  '6. Done. `09` patch row: money is no longer said to be lost; one animal could pay twice, and wages are now "correctly deducted" after a skip (not taken before: guess; patch 1.0.3).'),
 (REP, 'picture 079 shows a bare stomach too.', 'picture 079 shows a strip of waist too.'),
 (REP, 'Also Animal Shelter 2, which the check did not name: 24.99 (12.49 was this region\'s price).',
  "Also two that the check did not name: Animal Shelter 2 24.99 (not 12.49) and Puppy Park 4.99 (not 2.99; appid 4257660 is only its demo)."),
]
for f, a, b in E:
    p = f if os.path.isabs(f) else os.path.join(BASE, f)
    t = io.open(p, encoding='utf-8', newline='').read()
    if t.count(a) != 1:
        print('PROBLEM', f, t.count(a), a[:80]); continue
    io.open(p, 'w', encoding='utf-8', newline='').write(t.replace(a, b))
    print('ok', os.path.basename(p))
