import json,re,random
src=open('/home/user/gmwork/games/095-return-of-the-obra-dinn/_work/tmp/strict.py',encoding='utf-8').read()
i=src.index("S={"); j=src.index("'forget':L[")
ns={}; exec(src[i:j]+"}",ns); S=ns['S']
rows=[json.loads(l) for l in open('/home/user/gmwork/games/095-return-of-the-obra-dinn/_work/reviews/raw.jsonl',encoding='utf-8')]
S['back']=r'revers(e|ed)|backwards?|non.?linear|out of order|倒叙|倒敘|rückwärts|обратном порядке|envers'
S['tut']=r'tutorial|tutoriel|教程|引导|引導|обучени|туториал|튜토리얼|チュートリアル'
for k in ('sick','price','back','tut'):
    c=re.compile(S[k],re.I|re.S)
    for s in 'NP':
        h=[(r['n'],re.sub(r'\s+',' ',r['text'])) for r in rows if (r['n'] or '?')[0]==s and c.search(re.sub(r'\s+',' ',r['text']))]
        random.seed(2026); sm=random.sample(h,min(12,len(h)))
        print('=====',k,s,len(h))
        for a,t in sorted(sm,key=lambda x:int(x[0][1:])):
            m=c.search(t); print(a,'|',t[max(0,m.start()-75):m.end()+75])
