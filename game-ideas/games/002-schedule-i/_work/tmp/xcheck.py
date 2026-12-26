import re
base='D:/Omar Games/games/002-schedule-i/'
src=open(base+'_work/pages/pcgamer-com-games-sim-best-schedule-1-mixing-recipes-guide-75938.txt',encoding='utf-8').read().splitlines()
def norm(x):
    x=x.strip().lower().replace('viagra','viagor').replace('mouthwash','mouth wash').replace('cukes','cuke').replace('flu med','flu medicine').replace('flu medicineicine','flu medicine').rstrip('.')
    return x
def effs(x): return sorted(e.strip().lower().rstrip('.') for e in x.split(',') if e.strip())
rows=[]
for L in src:
    if not L.startswith('| ') or '$' not in L: continue
    c=[x.strip() for x in L.strip().strip('|').split('|')]
    if len(c)<3: continue
    if re.fullmatch(r'\$[\d,]+\+?',c[1]):
        strain,ing_s,price,ef_s='?',c[0],c[1],c[2]
    else:
        strain,ing_s=c[0],c[1]; m=re.search(r'Sell Price:\s*\$([\d,]+)',c[2]); price='$'+m.group(1) if m else None
        e=re.search(r'Effects?:\s*(.*)',c[2]); ef_s=e.group(1) if e else ''
    ing_s=re.sub(r'^Ingredient Cost:\s*\$[\d,]+\s*','',ing_s,flags=re.I)
    ing=tuple(norm(i).replace('mean bean','mega bean') for i in ing_s.split(',') if i.strip())
    rows.append((strain,ing,price.replace('$','').replace(',','').rstrip('+') if price else None,effs(ef_s)))
t=open(base+'02-content.md',encoding='utf-8').read(); t=t[t.index('## 8b.'):t.index('## 9. ')]
tbl=[]; cur=None
for L in t.splitlines():
    if L.startswith('**') and ':' in L: cur=L
    c=[x.strip() for x in L.strip().strip('|').split('|')]
    if len(c)==4 and re.fullmatch(r'[GBMS, ]+',c[3]):
        tbl.append((cur,tuple(norm(i) for i in c[0].split(',')),re.sub(r'\D','',c[2].split('(')[0]) or c[2],c[1],c[3],c[2]))
print('source rows',len(rows),'table rows',len(tbl))
used=set()
for r in rows:
    strain,ing,price,ef=r
    cand=[k for k,x in enumerate(tbl) if x[1]==ing]
    if not cand: print('NOT IN TABLE:',strain,ing,price); continue
    ok=False
    for k in cand:
        x=tbl[k]
        te=effs(re.sub(r'\[.*?\]|\(.*?\)','',x[3]))
        if x[2]==price and te==ef: ok=True; used.add(k)
    if not ok:
        x=tbl[cand[0]]; used.add(cand[0])
        te=effs(re.sub(r'\[.*?\]|\(.*?\)','',x[3]))
        print('DIFF:',strain,ing,'| src',price,'| tbl',x[5],'| src-only',sorted(set(ef)-set(te)),'tbl-only',sorted(set(te)-set(ef)), '| line:',(x[3]+' '+x[5])[:200])
print('table rows with G not matched:',[ (x[1],x[5]) for k,x in enumerate(tbl) if 'G' in x[4] and k not in used])
