import re,glob
base='D:/Omar Games/games/002-schedule-i/'
f=sorted(glob.glob(base+'_work/pages/gamersheroes-com-game-guides-schedule-1-mixer-guide*'))[0]
src=open(f,encoding='utf-8').read().splitlines()
names=['Cuke','Banana','Paracetamol','Donut','Viagor','Mouth Wash','Flu Medicine','Gasoline','Energy Drink','Motor Oil','Mega Bean','Chili','Battery','Iodine','Addy','Horse Semen']
S={}; cur=None
heads={'coke':'cuke','flu medicine':'flu medicine','gasoline':'gasoline','donut':'donut','energy drink':'energy drink','mouthwash':'mouth wash','motor oil':'motor oil','banana':'banana','iodine':'iodine','paracetamol':'paracetamol','viagra':'viagor','mega been':'mega bean','addy':'addy','battery':'battery','horse semen':'horse semen','chili':'chili'}
for L in src:
    t=L.strip()
    if t.startswith('## '): cur=None
    if t.startswith('### '):
        h=t[4:].lower(); cur=None
        for k,v in heads.items():
            if h.startswith(k): cur=v
    m=re.match(r'^[\u2022\-\*]\s*If\s+(.*?)\s*(?:\u2192|->)\s*(.*)$',t)
    if m and cur: S.setdefault(cur,[]).append((m.group(1).strip(),m.group(2).strip()))
    elif t.startswith('\u2022') and cur: S.setdefault(cur+' ?',[]).append(t)
print({k:len(v) for k,v in S.items()})
def n(x): return re.sub(r'\s+',' ',x.lower().replace('-',' ').replace('eurphoric','euphoric').replace('schizophrenia','schizophrenic').replace('add explosive','explosive')).strip()
doc=open(base+'02-content.md',encoding='utf-8').read(); doc=doc[doc.index('## 8a.'):doc.index('## 8b.')]
D={}
for L in doc.splitlines():
    c=[x.strip() for x in L.strip().strip('|').split('|')]
    if len(c)==4 and c[0].lower() in [x.lower() for x in names]:
        pairs=[tuple(n(y) for y in re.sub(r'\(.*?\)','',p.replace('**','')).split('→')) for p in (c[2]+'; '+c[3]).split(';') if '→' in p]
        D[c[0].lower()]=set(pairs)
for k in [x.lower() for x in names]:
    src_pairs=set()
    for a,b in S.get(k,[]):
        a2=re.sub(r'\(.*?\)|\bAND\b.*|\bwithout\b.*|\bbut\b.*|,.*','',a); src_pairs.add((n(a2),n(re.sub(r'\(.*?\)|,.*','',b))))
    d=D.get(k,set())
    if src_pairs!=d: print(k.upper(),'| doc-only',sorted(d-src_pairs),'| source-only',sorted(src_pairs-d))
    else: print(k.upper(),'same',len(d))
