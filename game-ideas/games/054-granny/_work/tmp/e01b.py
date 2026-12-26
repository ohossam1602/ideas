p = r'D:/Omar Games/games/054-granny/01-gameplay.md'
s = open(p, encoding='utf-8').read()
a = '"If the player makes noise, Granny will go directly to the source.'
assert s.count(a) == 1
s = s.replace(a, 'The maker puts it this way: "Granny hears everything. If you drop something on the floor, she will come running." (dvlopergames.com, 2026-12-25). A player adds the other half: ' + a)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
