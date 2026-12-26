import json, sys, re
sys.stdout.reconfigure(encoding='utf-8')
R={}
for l in open('D:/Omar Games/games/045-bendy-and-the-ink-machine/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): R[r['n']]=r
n=int(sys.argv[1])
pats=sys.argv[2:]
for p in pats:
    pid,_,kw=p.partition(':')
    r=R[pid]; t=r['text'].replace('\n',' ')
    print('==',pid,r['date'],'votes',r['helpful'],r['language'],'hrs',r['hours_then'])
    if kw:
        for m in list(re.finditer(kw,t,re.I))[:2]:
            print('   ...',t[max(0,m.start()-n):m.end()+n])
    else:
        print('  ',t[:n*3])
