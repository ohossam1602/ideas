def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t)
ed('02-content.md',[
('The list of the 15 was not found.','Named by guides, players and pictures are seven: molineria (its dried flower is the seed, N746), tobacco, plantain lily (`030-painted-boxes-with-plantain-lily.jpg`), quassia, banana, guanabana, monstera (Lightyellowsimple). The other eight were not found.'),
('stone blade; bake in the forge.','stone blade; bake in the forge. The mould itself is one mud brick; a brick is 2 mud and 1 ash (Pro Game Guides, Steamah).'),
('Large basket: 18 sticks, 6 ropes. Box:','Large basket: 18 sticks, 6 ropes. The small one holds stone, obsidian, charcoal, bones and planks, the large one big stones, green coconuts and mud bricks; shelves take most of what fits the bag, but no weapons and sticks (Creepy Jar, August 2023). Box:'),
('| Blowpipe; dart | long bamboo stick, 2 ropes; bamboo stick, fibre, frog venom |','| Blowpipe; dart | long bamboo stick, 2 ropes (Pro Game Guides: 1); bamboo stick, fibre, frog venom, one frog for five darts |'),
])
ed('01-gameplay.md',[
('by one guide two lumps of mud and one ash each (Steamah); PinDrop','by two guides two lumps of mud and one ash each (Steamah, Pro Game Guides); PinDrop'),
])
s=open('_work/tmp/w2/src.py',encoding='utf-8').read()
s=s.replace("'bonusstage':'Review',","'bonusstage':'Review','progameguides-recipes':'56 recipes, second source','creepyjar-storage':'Sledge, lift, shelves, baskets','lightyellowsimple-plants':'Plants worth growing',")
open('_work/tmp/w2/src.py','w',encoding='utf-8').write(s)
