import json,re,random,sys
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/044-madison/'
R={r['n']:r for r in (json.loads(l) for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8')) if r['n']}
cited=[]
for f in ['08-what-players-liked.md','09-what-players-disliked.md']:
    t=open(base+f,encoding='utf-8').read()
    cited+=re.findall(r'\b([NP][0-9]{1,3})\b',t)
skip={'N315','N76','N155','P18','N246','N427','N42','P13','N151','P40','P96','P779','N439','N434'}
cited=sorted(set(c for c in cited if c in R and c not in skip))
random.seed(2)
for c in random.sample(cited,5):
    r=R[c]
    print(c,r['date'],r['hours_then'],r['helpful'],'::',r['text'][:700].replace('\n',' '))
    print()
