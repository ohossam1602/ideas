import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
for n in ['N412','P364','P893','N327','N76','N321','P322','P103']:
    t=rows[n]['text'].replace('\n',' / ')
    m=re.search(r'suicid|trigger|warning|слайд|половин|clue|album|альбом|foto|photo|shak|alb',t,re.I)
    i=m.start() if m else 0
    print(n,len(t),'|',t[max(0,i-300):i+500])
