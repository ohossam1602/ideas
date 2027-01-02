import json,sys
sys.stdout.reconfigure(encoding='utf-8')
d={}
for l in open(sys.argv[1],encoding='utf-8'):
    r=json.loads(l); d[r['n']]=r
for n in sys.argv[2:]:
    r=d[n]; print('###',n,r['date'],'votes',r['helpful'],r['language'],r['hours_then'],'\n',' '.join(r['text'].split()),'\n')
