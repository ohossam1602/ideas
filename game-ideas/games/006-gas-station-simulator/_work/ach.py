import re, io, sys
p = sys.argv[1]
t = [l.strip() for l in io.open(p, encoding='utf-8') if l.strip()]
i = next(k for k, l in enumerate(t) if l.startswith('### 100 achievements'))
j = next(k for k, l in enumerate(t) if l.startswith('### Top games'))
rows, cur = [], []
for l in t[i+1:j]:
    if re.fullmatch(r'\d+%', l):
        rows.append((cur[0], ' '.join(cur[1:]), l)); cur = []
    else:
        cur.append(l)
out = io.open(sys.argv[2], 'w', encoding='utf-8')
for r in rows:
    out.write('\t'.join(r) + '\n')
print(len(rows), cur)
for r in rows: print(' | '.join(r))
