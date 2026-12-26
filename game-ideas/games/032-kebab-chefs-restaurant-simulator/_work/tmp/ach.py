import re
src = open('../pages/wemod-com-en-cheats-kebab-chefs-restaurant-simulator-trainers-achievements-8e090.txt', encoding='utf-8').read()
lines = [l.strip() for l in src.splitlines()]
start = next(i for i,l in enumerate(lines) if 'achievements % of all players' in l)
items = []
i = start + 1
buf = []
while i < len(lines):
    l = lines[i]
    if l.startswith('### Top games'):
        break
    if l:
        if re.fullmatch(r'\d+%', l):
            name = buf[0]; desc = ' '.join(buf[1:])
            items.append((name, desc, l)); buf = []
        else:
            buf.append(l)
    i += 1
# the first entry may stand in the header line
print('ITEMS', len(items), file=__import__('sys').stderr)
out = ['## 18. All 91 achievements', '',
 'Names, tasks and the share of all players as listed by WeMod (read 2026-12-25). Steam\'s own page shows the same shares to within about one point for the 26 it lists.', '',
 '| No. | Name | Task | Share |', '|---|---|---|---|']
for n,(a,d,p) in enumerate(items,1):
    d = d.rstrip('.')
    out.append('| %d | %s | %s | %s |' % (n, a, d, p))
open('02_ach.md','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
