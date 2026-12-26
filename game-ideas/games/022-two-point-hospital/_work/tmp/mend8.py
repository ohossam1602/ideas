import io, sys

R = []


def r(f, old, new):
    R.append((f, old, new))


r('00-overview.md',
  'by Mark Webley, Gary Carr and Ben Hymers, who had made Theme Hospital (1997), Black & White and Fable at Bullfrog and Lionhead',
  'by Mark Webley, Gary Carr and Ben Hymers; Webley and Carr had worked on Theme Hospital (1997), Black & White and the Fable series at Bullfrog and Lionhead')

r('04-art-and-look.md',
  '| Head Office | dark metal, warning stripes | steel | giant plunger over a gyroscope | the plunger | 075 |',
  '| Head Office | blue panels above, grey-green below | grey studs | gyroscope that spins the patient over a giant plunger, warning stripes on the machine | the plunger | 075 |')
r('04-art-and-look.md', '- No night outside of the Halloween mode, only one floor per building.',
  '- No night in the base game outside the Halloween mode; only one floor per building.')

r('03-progression-and-economy.md',
  'In other words: most people leave after about a third of the towns.',
  'In other words: most players never reach 15 stars, a third of the base stars.')
r('03-progression-and-economy.md',
  'So real novelties come for about ten hospitals; the last three bring only old rules mixed anew. Players feel this exactly there (09-1).',
  'So new rooms and rules keep coming up to the eleventh hospital, Grockle Bay; the last four mostly mix old ones anew. Players complain of the sameness (09-1).')
r('03-progression-and-economy.md',
  'seven hospital packs of three towns each at $8.99 between December 2018 and March 2022, one every 3 to 13 months; small item packs beside them',
  'seven hospital packs of three towns each between December 2018 and March 2022, one every 3 to 13 months, list price $8.99 today (Off the Grid started at $9.99, Steam news); small item packs beside them')

r('02-content.md', '| Important visitors | 9 base + add-on persons | all of the base game |',
  '| Important visitors | 9 with rewards and 1 nuisance in the base game, + add-on persons | all of the base game |')
r('02-content.md', "| Agatha Sphere | head of The Orb Foundation | 8 reputation |\n",
  "| Agatha Sphere | head of The Orb Foundation | 8 reputation |\n\nJumbo McNally, head of a rival chain, also walks through: he drops litter, lowers happiness, clogs toilets and damages machines, and gives no reward (TVT).\n")
r('02-content.md', 'K = one-time price in Kudosh to unlock, $ = price of each piece.',
  'K = one-time price in Kudosh to unlock, $ = price of each piece, "?" = price not found (GP, LG, TG and the pictures were searched).')
r('02-content.md', 'Potty Mouth ($9,600?, Lower Bullocks)', 'Potty Mouth ($9,600 by GP alone, not confirmed; Lower Bullocks)')
r('02-content.md', "Speed Dating with the Yesterizer (sends people home to their time; no cure)",
  "Speed Dating with the Yesterizer (sends people home to their time; no cure; the dating joke is not for ours: make it a departure gate)")
r('02-content.md', '6 items (Tombola, Cake Sale, Coin Drop, Wall Dressing, Hat Stand, Costume Chest)',
  '6 items (Tombola, a lottery and not for ours: use a swap stall; Cake Sale, Coin Drop, Wall Dressing, Hat Stand, Costume Chest)')
r('02-content.md', '## 7. Machines and upgrades',
  '**Also not for ours** in these lists, with a clean idea each: Bogwarts (cured by witchcraft), the trait magic healing hands and the hat Wizard Chops: magic (a pupil who cannot stop studying, warm hands, a chef\'s hat). The names Reptile Dysfunction, Private Parts and Gurning Loins: puns on sex (plain monster, toy-army and face-pulling names). Heart Throb and the achievement Kissed by a Nurse: romance (a drummer\'s pulse, Frog Doctor).\n\n## 7. Machines and upgrades')

root = sys.argv[1]
cache = {}
for f, old, new in R:
    if f not in cache:
        cache[f] = io.open(root + '/' + f, encoding='utf-8', newline='').read()
    t = cache[f]
    o, n_ = old, new
    if '\r\n' in t:
        o, n_ = old.replace('\n', '\r\n'), new.replace('\n', '\r\n')
    n = t.count(o)
    if n != 1:
        print('NOT APPLIED', f, n, old[:80])
        continue
    cache[f] = t.replace(o, n_)
for f, t in cache.items():
    io.open(root + '/' + f, 'w', encoding='utf-8', newline='').write(t)
print('done', len(R))
