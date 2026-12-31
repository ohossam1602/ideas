import json,re,statistics as st
R=[json.loads(l) for l in open('/home/user/gmwork/games/070-human-fall-flat/_work/reviews/raw.jsonl')]
R=[d for d in R if d['n']]
print(len(R), list(R[0].keys()))
by={d['n']:d for d in R}
N=[d for d in R if d['n'][0]=='N']; P=[d for d in R if d['n'][0]=='P']
print(len(N),len(P))
for g in (N,P):
    print('total med',st.median([d['hours_total'] for d in g if d.get('hours_total') is not None]),'then',st.median([d['hours_then'] for d in g if d.get('hours_then') is not None]))
    print([ (d['n'],d['helpful']) for d in sorted(g,key=lambda x:-x['helpful'])[:12]])
print('P since 2020-05', sum(d['date']>='2020-05' for d in P), 'with text', sum(d['date']>='2020-05' and bool(d['text'].strip()) for d in P))
print(by['N152']['date'],by['N290']['date'])
lin=[d for d in R if re.search(r'linux|линукс|proton',d['text'],re.I)]
print('linux',len(lin)); 
for y in range(2016,2027): print(y,[d['n'] for d in lin if d['date'].startswith(str(y))])
print([ (d['n'],d.get('developer_answer')[:300]) for d in R if d.get('developer_answer')])
print(open('reviews/README.md').read())
