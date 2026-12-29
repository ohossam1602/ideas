import sys
f='01-gameplay.md'; t=open(f).read()
R=[
('"I tried to pick a frog" is told like a good joke (08, table); the body view shows five leeches at once.','240 of the 987 positive reviews tell their deaths as a joke (08), from the pretty frog one picks up to the banana with a spider behind it (P242).'),
('bandaged hands do not help (no source says so); hit it first, or take it only for darts and the cure','leave it, or hit it first; pick it up alive only for darts and for the cure, with tobacco dressings ready'),
('one arrow in the eye needs one.','one arrow to the head is enough.'),
('Costs of 90 buildings: 02.','Costs, as far as sources give them: 02.'),
('River mud and ash go into a mixer; four sticks and eight logs build it (Mejoress). It gives eight bricks at a time (N366).','Bricks come from river mud, by one guide two lumps of mud and one ash each (Steamah); PinDrop says that ash is needed for nothing but the dressing. A mixer of eight logs and four sticks (Mejoress) makes eight at a time (N366).'),
('81 places, near large trees; hisses, hard to see','81 places, near large trees; crackles, hard to see while still'),
('| Challenges | Seven single tasks (02) | 1 |','| Challenges | Seven single tasks (02) | 1 (no source speaks of more) |'),
('- **Bag** with five parts: weapons and tools; sticks and ropes; food; materials and pots; fire tools.','- **Bag** with five parts: weapons and tools; sticks and ropes; materials, pots and armour; food; fire tools.'),
(', wets the kindling, puts out',', puts out'),
('lights, keeps worms away from a bed beside it (Bloxodes)','lights, lowers the risk of worms in a bed beside it (Bloxodes)'),
('Burnt gives half as much.','Burnt gives about two thirds of cooked.'),
('(Gamepressure lists twelve; the blowpipe came in 2022).','(Gamepressure lists twelve; the blowpipe came in 2022, and PinDrop counts two-handed weapons as a family of their own).'),
('| 14 to 20 | A cry on the radio, a run through the night, a film | Then the machete is gone |','| 14 to 20 | Mia needs help; he goes after her over a bridge and a rope (patch notes of 2018 and 2019), then a film (N775) | Then machete and camp are gone (N335, N548) |'),
('The horde wants to put out the fire. If it does, the wave is lost. If not, bones and rewards come, such as metal arrow heads, and the totem grows.','The horde wants to put out the fire. If it does, the wave is lost. If not, a reward lies ready, such as metal arrow heads (news, 12 February 2024). The totem is improved with material, by the notebook page with bones.'),
]
for a,b in R:
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
open(f,'w').write(t)
