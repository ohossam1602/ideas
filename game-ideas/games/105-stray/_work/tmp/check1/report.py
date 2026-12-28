import json
from apply import E as CO
rows=json.load(open('rows.json'))
esc=lambda s:s.replace('|','\\|')
R=open('body.md').read()
c='| review | codes |\n|---|---|\n'+'\n'.join(f"| {n} | {' '.join(x if x[0]=='-' else '+'+x for x in cs)} |" for n,cs in CO)
t='| FILE | old text | new text | source |\n|---|---|---|---|\n'+'\n'.join('| '+' | '.join(esc(x) for x in r)+' |' for r in rows)
R=R.replace('@@CODES@@',c).replace('@@ROWS@@',t).replace('@@NR@@',str(len(rows))).replace('@@NC@@',str(len(CO)))
open('/home/claude/run/game-ideas/checks/105-1.md','w').write(R)
print(len(rows),len(CO),len(R.split()))
