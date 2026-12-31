R='/home/claude/gmwork/games/066-surgeon-simulator/'
E=[('10-similar-games.md','on the Nintendo DS, which he or she doesn\'t name (P373, translated)','on the Nintendo DS without naming it (P373, translated)'),
('09-what-players-disliked.md','Six bad reviews say, some without naming the add-on, that','Six bad reviews say, without naming the add-on, that'),
('02-content.md','without giving that reason (N265, N627, N848, N876, N944)','without giving that reason (N265, N627, N649, N848, N876, N944)'),
('04-art-and-look.md',"Two patients open the mouth: the Heavy takes the sandwich (`010-heavy-sandwich.jpg`), Trump's opens for the bottle (news 2016-06-09).","The Heavy's mouth takes the sandwich (`010-heavy-sandwich.jpg`); Trump's opens when the bottle is picked up (news 2016-06-09).")]
for f,o,n in E:
    s=open(R+f,encoding='utf-8').read(); assert s.count(o)==1,(f,o); open(R+f,'w',encoding='utf-8',newline='\n').write(s.replace(o,n))
