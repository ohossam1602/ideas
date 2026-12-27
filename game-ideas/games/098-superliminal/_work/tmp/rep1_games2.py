import json,re
R=[json.loads(l) for l in open('/home/user/gmwork/games/098-superliminal/_work/reviews/raw.jsonl',encoding='utf-8')]
R=[r for r in R if len(r['n'])>1]
def L(w): return r'(?i)(?<![a-z])(?:%s)(?![a-z])'%w
G={'Portal lat':L('portal|portale?s?')+r'|(?i:portal[12])','Portal other':r'(?i)портал|传送门|傳送門|ポータル|포탈|포털',
'Stanley lat':L("stanley(?:'?s)?|stanely|stanly|tsp"),'Stanley other':r'(?i)ст[эе]нл[иіе]|史丹|斯坦利|斯坦尼|斯坦雷|スタンリー|스탠리|스탠 ?리|스텐리',
'Antichamber':r'(?i)anti-? ?chamber|antechamber|антич[еэ]мб|アンチチャンバー|안티체임버|안티챔버|反间',
'Witness':r'(?i)(?<![a-z])the witness|(?<![a-z])witness(?![a-z])|见证者|見證者|ウィットネス|위트니스|더 위트',
'Talos':r'(?i)talos|塔罗斯|塔洛斯|талос|タロス|탈로스','Viewfinder':r'(?i)view ?finder|取景器|ビューファインダー|뷰파인더'}
import collections
S={}
for k,p in G.items():
    p=p.replace('(?i)','').replace('(?i:','(?:'); S[k]={r['n']:r['text'] for r in R if re.search(p,r['text'],re.I)}
def f(s): return len(s),sum(x[0]=='N' for x in s),sum(x[0]=='P' for x in s)
for a in ('Portal','Stanley'):
    S[a]={**S[a+' lat'],**S[a+' other']}
for k in S: print(k,f(S[k]))
print('other only',len(set(S['Portal other'])-set(S['Portal lat'])),len(set(S['Stanley other'])-set(S['Stanley lat'])))
u=set(S['Portal'])|set(S['Stanley']); print('union',f(u))
# generic hits: no capital Portal, not followed by digits, show context
for n in sorted(S['Portal'],key=lambda x:(x[0],int(x[1:]))):
    t=S['Portal'][n]
    if re.search(r'Portal(?!s)|PORTAL|portal ?[12]|传送门|傳送門|ポータル',t): continue
    c=[t[max(0,m.start()-25):m.end()+22].replace('\n',' ') for m in re.finditer(r'(?i)portal|портал|포탈|포털',t)]
    print(n,c[:2])
