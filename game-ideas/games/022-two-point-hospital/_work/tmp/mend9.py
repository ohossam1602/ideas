import io, sys

R = []


def r(f, old, new):
    R.append((f, old, new))


F = '02-content.md'
r(F, 'SN = goals from segmentnext.com, seen only as extracts of the search engine because the pages are gone,',
  'SN = star goals from segmentnext.com, whose pages are gone; read in their archived copies at web.archive.org,')
r(F, '| goals of 38 of the 45 base stars; of the add-ons only a part |',
  '| goals of all 45 base stars; of the add-ons those of Bigfoot and Pebberley Island and two single stars |')

# Lower Bullocks
r(F, 'level 6, own 2 buildings, cure 3 in the Pans Lab (picture 014) | not found | not found | Flottering |',
  'level 6, own 2 buildings, cure 3 in the Pans Lab (picture 014) | upgrade 2 machines, level 8, own 3 buildings (SN) | cure 20, level 10, attractiveness 65%, cure rate 70% (SN) | Flottering |')
# Smogley
r(F, 'Surgery, Head Office | not found | train 20, cure 30 in Surgery, rate 75%, level 12 (picture) | train 30, cure 50 in Surgery, rate 90%, level 16 (picture) | Duckworth (with Melt Downs) |',
  'Surgery, Head Office | train 10, cure 15 in Surgery, cure 5 Turtle Head (SN) | train 20, cure 30 in Surgery, rate 75%, level 12 (picture) | train 30, cure 50 in Surgery, rate 90%, level 16 (picture; SN says 12) | Duckworth (with Melt Downs) |')
# Grockle Bay
r(F, 'not confirmed (search extracts point to a value near $4,000,000 and 90% reputation) | Blighton (with Sweaty Palms) |',
  'value $4,000,000, attractiveness 80%, reputation 90%, rate 90% (SN) | Blighton (with Sweaty Palms) |')
# Pelican Wharf
r(F, 'cure 100, rate 60%, 3 people with Research III, 15 upgrades (SN) | not found | cure 500 (P661); the rest not found | Croquembouche |',
  'cure 100, rate 60%, 3 people with Research III, 15 upgrades (SN) | cure 200, rate 75%, 2 people with Research IV, 15 upgrades (SN) | cure 500, rate 90%, 1 person with Research V, 15 upgrades (SN) | Croquembouche (with Rotting Hill) |')
# Croquembouche
r(F, 'cure 250, rate 70%, reputation 70%, value $2,500,000 (SN) | not found | cure 1,000, rate 90%, reputation 90%, value $10,000,000 (SN, N611) | end of the career |',
  'cure 250, rate 70%, reputation 70%, value $2,500,000 (SN) | cure 500, rate 80%, reputation 80%, value $5,000,000 (SN) | cure 1,000, rate 90%, reputation 90%, value $10,000,000 (SN, N611) | end of the career |')
r(F, 'cure 500, 90%, morale 95%, value $5,000,000 (SN) | Croquembouche |',
  'cure 500, 90%, morale 95%, value $5,000,000 (SN) | Croquembouche (with Pelican Wharf) |')

r(F, 'Not found: stars 2 and 3 of Lower Bullocks (they stand on pages that refuse programs), star 1 of Smogley, star 2 of Pelican Wharf and of Croquembouche. One more third-star list was read off a player\'s German screenshot that does not name its hospital: cure 500, reputation 95%, staff morale 95%, hospital value $5,000,000 (Steam community; closest to Rotting Hill).',
  'A player\'s German screenshot shows a third-star list without naming its hospital: cure 500, reputation 95%, staff morale 95%, value $5,000,000 (Steam community). It fits Rotting Hill, where SN says reputation 90%.')

# add-ons
r(F, '2: cure 100, 5 campaigns, a level-5 Doghouse (SN) |',
  '2: cure 100, 5 campaigns, a level-5 Doghouse; 3: cure 200, reputation 95%, 8 campaigns, staff morale 80% (SN) |')
r(F, '1: cure 150, catch ghosts (180, Jump Dash Roll), value $1,500,000 (SN, garbled) |',
  '1: cure 150, catch 180 ghosts, value $1,500,000, attractiveness 70%; 2: cure 300, 300 ghosts, value $3,000,000, cure 25 Monster Mishmash; 3: cure 600, staff morale 90%, value $5,000,000, rate 90% (SN) |')
r(F, 'clear the wrecks before the licence; janitors without skills; lightning, tornado, frogs | only garbled |',
  'clear the wrecks before the licence; janitors without skills; lightning, tornado, frogs | 1: rate 70%, train 12 janitors, cure 10 Blank Look, water 40 plants; 2: rate 80%, 12 janitors, attractiveness 75%, 15 upgrades; 3: rate 90%, 20 trained janitors, sweep 150 litter, value $2,500,000 (SN page "Pebberley Island"; that it means the Reef is a guess) |')
r(F, '1: finish wave 10; wave 7 = 40 patients, 55% (picture) |',
  '1: finish wave 10 ($15,000); 2: a later wave, number missing at SN ($25,000); 3: wave 30 ($35,000, an 8-Ball Sign) (SN); wave 7 = 40 patients, 55% (picture) |')
r(F, 'Correcting Pool (Screwball, a giant 8-ball head; that it belongs to this pack is a guess)',
  'Correcting Pool (Screwball, a giant 8-ball head; the star prizes of Topless Mountain are Screwball posters and an 8-Ball Sign)')

root = sys.argv[1]
cache = {}
for f, old, new in R:
    if f not in cache:
        cache[f] = io.open(root + '/' + f, encoding='utf-8', newline='').read()
    t = cache[f]
    n = t.count(old)
    if n != 1:
        print('NOT APPLIED', f, n, old[:90])
        continue
    cache[f] = t.replace(old, new)
for f, t in cache.items():
    io.open(root + '/' + f, 'w', encoding='utf-8', newline='').write(t)
print('done', len(R))
