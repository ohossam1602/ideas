import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(r'\bload|\bsave|sauvegard|guardad|partida|speicher|spielstand|存档|读档|讀檔|存檔|сохран|загруз|세이브|저장',re.I)
skip={'N867','N908','N917','N952','N954','N972','N997','N998','N1008','N647','N701'}
m=[r for r in rows if r['kind']=='negative' and r['n'] and r['date']>='2024-01-01' and p.search(r['text']) and r['n'] not in skip]
print(len(m))
for r in m:
    t=' '.join(r['text'].split()); x=p.search(t)
    print(r['n'],r['date'],r['language'],t[max(0,x.start()-50):x.start()+80])
