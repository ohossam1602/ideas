import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
R=[r for r in R if r.get('text')]
games={'Amnesia':r'amnesia|амнези|失忆症','Alien':r'alien:? ?isolation|изоляц|异形','SOMA':r'\bsoma\b|сома\b','Outlast 2':r'outlast ?(2|ii)\b|аутласт ?2|逃生2|逃生 2','Trials':r'trials|试炼','Bunker':r'bunker|бункер','Penumbra':r'penumbra|пенумбр|半影','Darkwood':r'darkwood|阴暗森林','Visage':r'\bvisage\b','Layers':r'layers of fear|слои страха|层层恐惧','P.T.':r'\bP\.T\.|\bPT\b(?![a-z])|静冈','Slender':r'slender|слендер','RE':r'resident evil|biohazard|生化危机|резидент'}
allhit={}
for k,p in games.items():
    rx=re.compile(p) if k=='P.T.' else re.compile(p,re.I)
    h=[r for r in R if rx.search(r['text'])]
    allhit[k]=set(r['n'] for r in h)
    print(k,len(h),'neg',sum(r['kind']=='negative' for r in h),'pos',sum(r['kind']=='positive' for r in h))
u=set()
for k in ['Amnesia','Penumbra','Alien','SOMA','Layers']:
    u|=allhit[k]
print('union neg', len([n for n in u if n.startswith('N')]))
for k in ['P.T.','Trials','Bunker','Darkwood','Visage']:
    print(k, sorted(allhit[k])[:20])
