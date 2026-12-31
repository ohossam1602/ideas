R='/home/claude/gmwork/games/066-surgeon-simulator/'
E=[('04-art-and-look.md',"The Heavy's mouth takes the sandwich (`010-heavy-sandwich.jpg`); Trump's","The Heavy's mouth stands open, also with the sandwich held against it (`010-heavy-sandwich.jpg`); whether he eats it was not found. Trump's"),
('05-story-and-characters.md','The patient sleeps with open mouth and takes a sandwich (pictures 005, 010)','The patient sleeps with open mouth; one can hold a sandwich to it (pictures 005, 010)'),
('02-content.md','a big sandwich to feed him (010)','a big sandwich to hold to his mouth (010)'),
('images/index.md','the reaction of the open mouth sells it','the open mouth sells it')]
import re
k=open(R+'_work/keep.txt',encoding='utf-8').read()
if k.count('the reaction of the open mouth sells it')==1: E.append(('_work/keep.txt',)+E[-1][1:])
for f,o,n in E:
    s=open(R+f,encoding='utf-8').read(); assert s.count(o)==1,(f,o); open(R+f,'w',encoding='utf-8',newline='\n').write(s.replace(o,n))
print(len(E))
