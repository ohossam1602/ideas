import json,re,sys
R=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'(?i:visage|visaje|визаж|비사지|ヴィサージュ|面容|面貌|p\.\s?t(?![a-z])|silent ?hills|playable teaser)|(?<![A-Za-z])(PT|P T|ПТ|П\.Т)(?![A-Za-z])')
P=[r for r in R if r.get('n','').startswith('P')]
print('upper bound, positive reviews naming Visage or P.T. in any spelling:',len([r for r in P if rx.search(r['text'])]),'of',len(P))
