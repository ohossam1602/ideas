import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
names={
 'BioShock':r'bio ?shock|биошок|生化奇兵|バイオショック|바이오쇼크',
 'Dark Revival':r'dark revival|batdr|bendy 2|second game|sequel',
 'FNAF':r'fnaf|five nights|freddy|фнаф|玩具熊',
 'Poppy Playtime':r'poppy|huggy|поппи|хагги',
 'Outlast':r'outlast|逃生|аутласт',
 'Amnesia':r'amnesia|амнези|失忆症',
 'Hello Neighbor':r'hello neigh|secret neigh|привет,? сосед|你好,?邻居',
 'Garten of Banban':r'banban|банбан',
 'Cuphead':r'cuphead|капхед|茶杯头',
 'Little Nightmares':r'little nightmare|小小梦魇',
 'Layers of Fear':r'layers of fear',
 'Alien Isolation':r'alien:? isolation|alien isolation|异形',
 'Resident Evil':r'resident evil|生化危机|バイオハザード',
 'Portal':r'\bportal\b',
 'Fallout':r'fallout',
 'Borderlands':r'borderlands',
 'SOMA':r'\bsoma\b',
 'Slender':r'slender',
 'Alice Madness':r'madness returns|american mcgee',
 'Epic Mickey':r'epic mickey',
 'Undertale':r'undertale',
 'Friendly Neighborhood':r'friendly neighborhood',
 'Penumbra':r'penumbra','Silent Hill':r'silent hill','Half-Life':r'half.?life','Dishonored':r'dishonored','Lethal/other':r'choo.?choo',
 'Mouse PI':r'mouse:? p\.?i',
}
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
print(len(R), R[0].keys())
for k,p in names.items():
    rx=re.compile(p,re.I)
    hit=[r for r in R if r.get('text') and rx.search(r['text'])]
    n=sum(1 for r in hit if r['n'].startswith('N')); print(f"{k}: {len(hit)} (N {n}, P {len(hit)-n})")
