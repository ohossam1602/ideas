f='02-content.md'; t=open(f).read()
R=[
('| Crafting recipes | 80, of which 62 stand below |','| Crafting recipes | 80, of which about 60 stand below |'),
('| Buildings | 118, of which 77 stand below with costs |','| Buildings | 118 with their bamboo forms; 63 stand below with costs |'),
('64 drinks and soups; about 60 values below','64 drinks and soups; some 40 values below'),
('| **First vision**: village at night, Mia among the people |','| **First vision**; the way out of the first valley |'),
(' The boat of Spirits moves only in films.',''),
('Drum: 2 logs, 2 young tapir skins, 2 ropes.','Drum (a building): 2 logs, 2 young tapir skins, 2 ropes (Mejoress).'),
('The regions are named here by us; the game names places, not regions.','The regions and their borders are our reading of the coordinates; the game names places, not regions.'),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
open(f,'w').write(t)
