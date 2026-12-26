p = r'D:\Omar Games\checks\027-2.md'
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep('another built rooms for over 50 (N49)', 'another made ten places of each kind for the achievements and writes what happens with 50 or more (N49)')
rep('`02` "Challenges" says some houses have none', '`02` "The four challenge hotels" says some houses have none')
rep('I found none who names 10.', 'the one I found who names 9 to 10 dollars (a Prologue player) says it is not worth that much.')
rep('- `03`, the table of opposite opinions: "(53 h)"', '- `03` section 6, the table of opposite opinions: "(53 h)"')
rep('- `01`, "Difficulty", Medium:', '- `01` section 3 "Difficulty", Medium:')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
