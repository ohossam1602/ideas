import json,re,sys
R=[json.loads(l) for l in open('_work/reviews/raw.jsonl')]
want=sys.argv[1:]
for l in open('_work/tmp/topics2.txt'):
    if not l.strip(): continue
    name,s,rx=l.rstrip('\n').split('|',2); c=re.compile(rx,re.I)
    n=[r for r in R if str(r['n']).startswith('N') and c.search(r['text'])]
    p=[r for r in R if str(r['n']).startswith('P') and c.search(r['text'])]
    print('##',name,len(n),len(p))
    if name.split()[0] in want:
        for r in n:
            m=c.search(r['text']);t=r['text'].replace('\n',' ')
            print(r['n'],t[max(0,m.start()-45):m.end()+55][:210])
