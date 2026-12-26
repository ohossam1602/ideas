p=r'D:\Omar Games\games\052-hello-neighbor\images\index.md'
t=open(p,encoding='utf-8').read()
pairs=[
('and the most popular "goal" of many players (empty his whole house) was never given by the game.',
 'and a goal that some players set themselves (carry his whole furniture into their own house: reviews P188, P892, P1044) was never given by the game.'),
('Seeing the enemy helpless from close up makes him a person, and a visible daily routine is what players missed most in the final game (see 09).',
 'Seeing the enemy helpless from close up makes him a person; his daily routine of eating, sleeping and watering flowers is what several fans of the early builds missed in the final game (N524, P476, see 09).'),
('A black bear trap with saw teeth lies open on the toilet of the green-tiled bathroom, the aim dot on it.',
 'A black bear trap with saw teeth stands open on the seat of a toilet, the aim dot on it; brown wall tiles, green floor tiles. Whether the neighbour or the player put it there cannot be seen.'),
('A framed photo lying behind a bed: the neighbour with moustache,',
 'A framed photo on the floor beside a piece of teal wooden furniture, with a doll at the left: the neighbour with moustache,'),
('but the picture also shows why players called the level too dark.',
 'but almost nothing else can be made out: players complained of rooms that are too dark in a game without a brightness setting (see 09).'),
]
for a,b in pairs:
    assert t.count(a)==1,(t.count(a),a)
    t=t.replace(a,b)
open(p,'w',encoding='utf-8',newline='\n').write(t)
print('ok')
