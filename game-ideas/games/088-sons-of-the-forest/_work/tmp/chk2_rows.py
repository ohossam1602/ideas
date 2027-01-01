B='/home/user/gmwork/games/088-sons-of-the-forest/'
rows=[('03-progression-and-economy.md','(P295 pays 29 EUR in April 2024)'),
('03-progression-and-economy.md','P287, P593, P295'),
('03-progression-and-economy.md','Batteries, circuit boards'),
('03-progression-and-economy.md','short in some phases'),
('01-gameplay.md','the bars empty "extraordinarily quickly" (N299, April 2024)'),
('01-gameplay.md','P225 needed half an hour for some ways'),
('02-content.md','not described; P255 compares her with a comic hero with claws'),
('07-controls-and-interface.md','Shown only when they change (guess)'),
('04-art-and-look.md','Warm breath on cold days'),
('00-overview.md','Players say about 30 people (P33) or only five (P730)'),
]
for f,o in rows: print(open(B+f,encoding='utf8').read().count(o),f,o)
