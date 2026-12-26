import json,re,sys,io,statistics as st
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8') if l.strip()]
R=[d for d in R if d['text'].strip()]
neg=[d for d in R if d['kind']=='negative']; pos=[d for d in R if d['kind']=='positive']
print('n',len(R),'neg',len(neg),'pos',len(pos))
def c(pat,S): rx=re.compile(pat,re.I); return sum(1 for d in S if rx.search(d['text']))
print('Turkish', c(r'turkish|t[uü]rk[cç]e|turc\b|土耳其',R))
v=r'youtube|you tube|\byt\b|b站|bilibili|油管|ютуб'
print('video tutorials neg,pos', c(v,neg), c(v,pos))
print('neg under2h', sum(1 for d in neg if d['hours_then']<2), '2-10', sum(1 for d in neg if 2<=d['hours_then']<10), '>100', sum(1 for d in neg if d['hours_then']>100))
print('refunded neg,pos', sum(1 for d in neg if d['refunded']), sum(1 for d in pos if d['refunded']))
print('median hrs neg,pos', st.median([d['hours_then'] for d in neg]), st.median([d['hours_then'] for d in pos]), 'pos>43', sum(1 for d in pos if d['hours_then']>43), 'pos>100', sum(1 for d in pos if d['hours_then']>100))
print('workshop pos', c(r'workshop|创意工坊|工坊|ワークショップ|мастерск',pos))
print('animals pos', c(r'animal|tier|动物|動物|animaux|animales|животн|zwierz|animais|hewan|동물',pos))
