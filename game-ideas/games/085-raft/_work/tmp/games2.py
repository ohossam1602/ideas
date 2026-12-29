import json,re
R=[json.loads(l) for l in open('/home/user/gmwork/games/085-raft/_work/reviews/raw.jsonl',encoding='utf-8')]
P={'mc':r'(?<![A-Za-z])mc(?![A-Za-z])','ark':r'(?<![A-Za-z])(ARK|Ark)(?![A-Za-z])|方舟|(?<![а-я])арк(?![а-я])','rust':r'(?<![A-Za-z])(RUST|Rust)(?![A-Za-z])|腐蚀|(?<![а-я])раст(?![а-я])',
'minec':r'minecraft|майнкрафт|майнк|кубач|我的世界|麦块|麥塊|麥快|麦快|マインクラフト|マイクラ|마인크래프트|마크|minecr'}
S={}
for k,p in P.items():
    f=0 if k in('ark','rust') else re.I
    for r in R:
        if not r['n']: continue
        m=re.search(p,r['text'],f)
        if m:
            S.setdefault(k,[]).append(r['n'])
            if k in('mc','ark') : print(k,r['n'],re.sub(r'\s+',' ',r['text'][max(0,m.start()-18):m.end()+18]))
for k in S: print(k,len(S[k]))
u=set(S['mc'])|set(S['minec']); print('union',len(u)); 
for r in R:
    if r['n'] in S['minec']:
        m=re.search(P['minec'],r['text'],re.I)
        if m.group(0).lower() not in('minecraft','我的世界','майнкрафт'): print(r['n'],r['text'][max(0,m.start()-10):m.end()+10].replace('\n',' '))
