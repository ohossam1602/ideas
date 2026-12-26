import re
L=open('pages/steamcommunity-com-sharedfiles-filedetails-id-670115376-ff25e.txt',encoding='utf-8').read().splitlines()
man=open('../02-content.md',encoding='utf-8').read().splitlines()
rows={}
for l in man[74:100]:
    c=[x.strip() for x in l.strip().strip('|').split('|')]
    rows[c[0]]=c[1:]
def norm(s): return re.sub(r'[^a-z0-9]','',s.lower())
idx=[i for i,l in enumerate(L) if l.startswith('Incident Particulars')]
for i in idx:
    head=''
    for j in range(i-1,max(0,i-25),-1):
        if norm(L[j]) and any(norm(L[j])==norm(k) or norm(k) in norm(L[j]) and len(L[j])<60 for k in rows): head=L[j]; break
    blk=L[i:i+20]
    get=lambda p: next((re.search(p,x).group(1) for x in blk if re.search(p,x)),'?')
    a=get(r'Number of Dead Aliens:\s*(\d+)'); c=get(r'Number of Shell Casings:\s*(\d+)'); h=get(r'Number of Bullet Holes:\s*(\d+)'); d=get(r'(\d+)\s+(?:Dead|dead)')
    kinds=blk[0].split(':',1)[1].strip()
    key=next((k for k in rows if norm(k)==norm(head) or norm(k) in norm(head)),None)
    if key is None: print('NOHEAD',head,d,a,c,h,kinds); continue
    m=rows[key]
    md=re.search(r'\d+',m[0]).group(0)
    bad=[]
    if d!='?' and d!=md: bad.append(f'dead guide {d} manual {m[0]}')
    if a!='?' and a!=m[1]: bad.append(f'aliens guide {a} manual {m[1]}')
    if c!='?' and c!=m[2]: bad.append(f'casings guide {c} manual {m[2]}')
    if h!='?' and h!=m[3]: bad.append(f'holes guide {h} manual {m[3]}')
    gk=[norm(x) for x in kinds.split(',')]; mk=[norm(x) for x in m[4].split(',')]
    if sorted(gk)!=sorted(mk): bad.append(f'kinds guide [{kinds}] manual [{m[4]}]')
    if d=='?' : bad.append('dead count not found')
    print(key, 'OK' if not bad else bad)
