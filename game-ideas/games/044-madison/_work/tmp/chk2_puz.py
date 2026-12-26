import json,re,sys,random
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8')]
P=[r for r in R if r['n'].startswith('P')]
rx=re.compile(r"puzzle|enigm|énigme|acertij|rompecabez|r[aä]tsel|головолом|загадк|解谜|解密|謎|퍼즐|zagad|bulmaca|hádank|quebra",re.I)
random.seed(11)
hits=[r for r in P if rx.search(r['text'])]
print(len(hits))
for r in random.sample(hits,24):
    t=r['text'].replace('\n',' ')
    m=rx.search(t)
    a=max(0,m.start()-100); b=min(len(t),m.end()+170)
    print(r['n'],'::',t[a:b])
