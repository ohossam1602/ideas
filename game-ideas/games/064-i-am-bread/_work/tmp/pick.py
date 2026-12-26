import re, random, json
s=open('08-what-players-liked.md',encoding='utf-8').read()+open('09-what-players-disliked.md',encoding='utf-8').read()
ids=sorted(set(re.findall(r'\b([PN]\d{1,3})\b',s)))
random.seed()
pick=random.sample(ids,5)
print(len(ids),'cited; picked',pick)
R={json.loads(l)['n']:json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8') if l.strip()}
for n in pick:
    r=R[n]
    for line in s.split('\n'):
        if re.search(r'\b'+n+r'\b',line): print('  CITE',n,':',line[:400])
    print('  REVIEW',n,r['kind'],r['date'],r['language'],r.get('helpful'),r.get('hours_then'),':',r['text'][:700].replace('\n',' '))
    print()
