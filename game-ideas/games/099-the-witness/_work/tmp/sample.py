import json,random,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')]
random.seed(99)
for k,f in(('negative','sampleN'),('positive','sampleP')):
    S=random.sample([d for d in R if d['kind']==k],100); S.sort(key=lambda d:int(d['n'][1:]))
    o='\n'.join(f"[{d['n']} {d['hours_then']}h] "+re.sub(r'\s+',' ',d['text'])[:1300 if d['language'] not in('schinese','tchinese','japanese','koreana') else 500]+('…' if len(d['text'])>1300 else '') for d in S)
    h=len(o)//2; i=o.find('\n[',h)
    open(f'/home/claude/gmwork/games/099-the-witness/_work/tmp/{f}1.txt','w').write(o[:i]); open(f'/home/claude/gmwork/games/099-the-witness/_work/tmp/{f}2.txt','w').write(o[i:]); print(k,len(o))
