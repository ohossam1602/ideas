import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
pats={'surgeon':r'surgeon ?sim|surgeonsim|\bsurgeon\b','goat':r'goat ?sim|goatsim','octodad':r'octodad','darksouls':r'dark ?souls','qwop':r'qwop','goi':r'getting over it','katamari':r'katamari','fish':r'i am fish'}
for k,p in pats.items():
    rx=re.compile(p,re.I); print(k, sum(1 for r in R if rx.search(r['text'])))
# two-player wish
rx=re.compile(r'multi ?player|co-?op|two ?player|2 ?player|split ?screen|coop|cooperat',re.I)
m=[r['n'] for r in R if rx.search(r['text']) and r['kind']=='positive']
print('pos mention mp',len(m),m[:40])
# checkpoints
rx=re.compile(r'check ?point',re.I)
print('checkpoint neg',[r['n'] for r in R if rx.search(r['text']) and r['kind']=='negative'], 'pos',[r['n'] for r in R if rx.search(r['text']) and r['kind']=='positive'])
# early access on fridge
rx=re.compile(r'early ?access',re.I)
print('EA after 2016',[r['n'] for r in R if rx.search(r['text']) and r['date']>='2019'])
# worlds adrift
print('WA',len([r for r in R if re.search(r'world.?s? ?adrift',r['text'],re.I)]))
