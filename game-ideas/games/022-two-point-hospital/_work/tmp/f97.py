import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['n'] in ('N97',):
        t=' '.join(r['text'].split())
        for m in re.finditer(r'疫|传染|接种|流行病|瘟',t):
            print(t[max(0,m.start()-80):m.start()+80]); print('--')
