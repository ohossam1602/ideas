reps=[
 ('pots with sauce and soup, seven fried eggs and fish','pots with sauce and soup, six fried eggs and fish'),
 ('a lit firecracker is held in the hand','a lit firecracker hangs before the camera'),
 ('Orange blowtorch with blue flame in the hand,','Orange blowtorch with blue flame held before the camera,'),
 ('bun, cheese, tomato and meat hang to the side','the bun lid, a cheese slice and a thick red tomato slice have slid to the side'),
 ('plate with salmon and potatoes in front','plate with two potatoes, a red vegetable and chives in front'),
 ('Green beam of the scale mode makes an apple as big as a door; giant pumpkin, broccoli and aubergine in the room','Green beam of the scale mode blows up an apple to giant size; giant pumpkin, broccoli and a huge purple vegetable in the room'),
 ('around a heart cake with seven coloured layers','around a heart cake with six coloured layers'),
 ('around it burgers with fries, knives, tomatoes','around it burgers with fries, knives and a dish of small red round vegetables'),
 ('orange soup, big pots','plates of pale green soup with orange slices, big pots'),
 ('spatulas with icing, dyed small cakes, heart tins','spatulas with icing, coloured doughnuts, heart tins'),
 ('A big pizza with mushrooms, tomatoes and salami slices','A big pizza with mushrooms and salami slices (salami: pork, not for ours)'),
 ('a ready pizza is carried on a board','a ready pizza with strips of cured ham (pork, not for ours) and pepper rings is carried on a board'),
 ('Raw pizza with cheeses, bacon and pepperoni;','Raw pizza with cheeses, bacon and pepperoni (both pork, not for ours);'),
 ('violet aubergines, striped shrimps, pipette;','a purple vegetable and a cactus pad, striped shrimps, a black spoon;'),
 ('Shrimps in batter in the wire basket over glowing yellow oil, fish slices on the griddle beside it','Shrimps in the wire basket over glowing yellow oil, strips of food on the griddle beside it'),
 ('tray with rib steak, basket with a bun, dip and pasta','tray with rib steak, basket with a bun, a dip and ridged rolls in a paper wrap'),
]
for p in ['images/index.md','_work/keep.txt']:
    s=open(p,encoding='utf-8').read()
    for a,b in reps:
        if s.count(a)!=1: print(p,'MISMATCH',s.count(a),a[:60]); continue
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s)
print('done')
