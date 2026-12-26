import json,re,calendar,glob
def norm(s): return re.sub(r'\s+',' ',s.lower().replace('’',"'").replace('“','"').replace('”','"').replace('…','...'))
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
T=[(r,norm(r['text'])) for r in R]
MON={m:i for i,m in enumerate(['Jan','Feb','Mar','Apr','May','June','July','Aug','Sept','Oct','Nov','Dec'],1)}
MON.update({'Jun':6,'Jul':7,'Sep':9,'March':3,'April':4,'January':1,'August':8,'October':10,'November':11,'December':12,'February':2,'September':9})
for f in sorted(glob.glob('../0*.md')+glob.glob('../1[01]*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"]{12,})"([^"\n]{0,80}?)\(([^()]*?(?:19|20)\d\d[^()]*)\)',line):
            q,mid,par=m.groups()
            qn=norm(q).strip(' .,')
            parts=[p.strip(' .') for p in re.split(r'\.\.\.|…',qn) if len(p.strip(' .'))>7]
            if not parts: parts=[qn]
            hit=[r for r,t in T if all(p in t for p in parts)]
            if not hit: continue
            r=hit[0]
            dm=re.search(r'\b(Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec|Jun|Jul|Sep|March|April|January|February|August|September|October|November|December)\w* (20\d\d)',par)
            prob=[]
            if dm:
                mo=MON.get(dm.group(1)); yr=int(dm.group(2))
                y,mm,_=r['date'].split('-')
                if (int(y),int(mm))!=(yr,mo): prob.append('DATE %s vs %s'%(par,r['date']))
            hm=re.search(r'(\d+) h(?![a-z])',par)
            if hm:
                n=int(hm.group(1))
                if n!=r['helpful']: prob.append('H %d vs helpful %s hrs_then %s hrs_total %s'%(n,r['helpful'],r['hours_then'],r['hours_total']))
            vm=re.search(r'(\d+) helpful',par)
            if vm and int(vm.group(1))!=r['helpful']: prob.append('VOTES %s vs %s'%(vm.group(1),r['helpful']))
            hp=re.search(r'(\d+) hours played',par)
            if hp:
                n=int(hp.group(1))
                if not (abs(n-r['hours_total'])<=1.5 or abs(n-r['hours_then'])<=1.5): prob.append('HOURS %d vs then %s total %s'%(n,r['hours_then'],r['hours_total']))
            print(f[3:5],i,r['n'],'OK' if not prob else ' | '.join(prob),':',q[:60])
