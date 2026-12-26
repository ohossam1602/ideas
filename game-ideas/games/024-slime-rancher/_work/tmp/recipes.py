import glob,sys,re
p=[f for f in glob.glob("D:/Omar Games/games/024-slime-rancher/_work/pages/*wikiwiki*") ]
hit=None
for f in p:
    t=open(f,encoding='utf-8').read()
    if 'ドリル | LITE | 10 | 6' in t: hit=(f,t)
f,t=hit
print("FILE",f)
rows=[l for l in t.splitlines() if l.startswith('|')]
hdr=[r for r in rows if r.startswith('| 型 | 階級 | ピンク')][0]
cols=[c.strip() for c in hdr.strip('|').split('|')]
en=dict(zip(cols[2:],["Pink","Rock","Tabby","Phosphor","Rad","Boom","Honey","Puddle","Crystal","Hunter","Quantum","Fire","Dervish","Tangle","Mosaic","Saber","Gold","Jellystone","Slime Fossil","Strange Diamond","Indigonium","Glass Shard","Primordy Oil","Spiral Steam","Lava Dust","Deep Brine","Silky Sand","Buzz Wax","Hexacomb","Royal Jelly","Wild Honey","Pepper Jam","Manifold Cube"]))
print(len(cols),cols)
i=rows.index(hdr)
out=[]
for r in rows[i+1:]:
    c=[x.strip() for x in r[1:].split('|')]
    c=c+['']*(35-len(c))
    parts=[(en[cols[k]],c[k]) for k in range(2,35) if c[k]]
    out.append((c[0],c[1],parts))
for a,b,ps in out:
    print(a,'/',b,':',', '.join(f"{n} {m}" for m,n in ps))
print(len(out))
# plan list
j=[k for k,r in enumerate(rows) if r.startswith('| 種類 | 型 | 階級')][0]
from collections import Counter
cnt=Counter()
for r in rows[j+1:i]:
    c=[x.strip() for x in r[1:].split('|')]
    cnt[c[0]]+=1
print(cnt,sum(cnt.values()))
tot=Counter()
for a,b,ps in out:
    for m,n in ps: tot[m]+=int(n)
print(tot)
