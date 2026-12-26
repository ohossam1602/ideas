def edit(name, pairs):
    s = open(name, encoding='utf-8').read()
    for a, b in pairs:
        n = s.count(a)
        if n != 1:
            print('!! %s: %d times: %s' % (name, n, a[:80]))
            continue
        s = s.replace(a, b)
    open(name, 'w', encoding='utf-8', newline='\n').write(s)
edit('01-gameplay.md', [
 ('first under 7 minutes in the first days, then 3:46 (Polygon, 2019-09-23), later about 2:30 (search summary; speedrun.com refused).', 'under 7 minutes in the first days, then 3:46 (Polygon, 2019-09-23).'),
 ('The makers compare it to Mario running with a burning bottom (GamesRadar preview).', 'The makers compare it to Mario on fire, running uncontrollably (GamesRadar preview).'),
 ('Too much honking gets you thrown out (TV Tropes)', 'Honking too much, or being seen getting in, makes the person force you out (TV Tropes)'),
])
edit('02-content.md', [
 ('New:** a guard at the door, being thrown out, height', 'New:** a guard at the door who chases you out, height'),
 ('| Drag one in by its top while the owner is out, pull the handle | Unlucky |', '| First shut the shopkeeper in the garage; take an umbrella from the rack, honk at the shop so that the TV shop owner steps out, drag it in and pull the handle | Unlucky |'),
])
