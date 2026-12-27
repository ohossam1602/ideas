import json,re
R=[json.loads(l) for l in open('/home/user/gmwork/games/098-superliminal/_work/reviews/raw.jsonl',encoding='utf-8')]
R=[r for r in R if len(r['n'])>1]
G={
'Portal lat':r'(?i)\bportal\b|\bportal ?[12]\b|\bportale?\b',
'Portal other':r'(?i)портал|传送门|傳送門|ポータル|포탈|포털',
'Stanley lat':r'(?i)stanley|\btsp\b',
'Stanley other':r'(?i)стэнли|стенли|стенлі|史丹利|史丹尼|斯坦利|斯坦尼|スタンリー|스탠리|스탠리',
'Antichamber':r'(?i)anti-?chamber|antechamber|антикамер|反室|アンチチャンバー|안티체임버|逆转禁室',
'Witness':r'(?i)the witness|\bwitness\b|见证者|見證者|свидетел|ウィットネス|위트니스',
'Talos':r'(?i)talos|塔罗斯|塔洛斯|талос|タロス|탈로스',
'Manifold':r'(?i)manifold|无限花园|多重花园|манифолд',
'Viewfinder':r'(?i)viewfinder|view finder|取景器|ビューファインダー|뷰파인더|видоискат',
'Beginner':r"(?i)beginner'?s? guide|beginner’s guide|初学者指南|新手指南",
'Gorogoa':r'(?i)gorogoa|画中世界|畫中世界',
'Monument':r'(?i)monument valley|纪念碑谷|紀念碑谷|モニュメント',
'Turing':r'(?i)turing test|图灵测试',
'Quantum':r'(?i)quantum conundrum',
'Entropy':r'(?i)entropy cent',
'QUBE':r'(?i)q\.?u\.?b\.?e\b',
'Naissance':r'(?i)naissanc',
'Looker':r'(?i)the looker',
'Maquette':r'(?i)maquette',
'Baba':r'(?i)\bbaba\b',
'Museum':r'(?i)museum of sim',
'Inception':r'(?i)inception|盗梦空间|盜夢空間|全面啟動|начало|インセプション|인셉션',
}
S={k:{r['n'] for r in R if re.search(p,r['text'])} for k,p in G.items()}
def f(s): return len(s),sum(x[0]=='N' for x in s),sum(x[0]=='P' for x in s)
S['Portal all']=S['Portal lat']|S['Portal other'];S['Stanley all']=S['Stanley lat']|S['Stanley other']
S['P or S']=S['Portal all']|S['Stanley all']
for k in S: print(k,*f(S[k]), sorted(S[k])[:14] if len(S[k])<15 else '')
print('only other script Portal',len(S['Portal other']-S['Portal lat']),'Stanley',len(S['Stanley other']-S['Stanley lat']))
# generic lower-case portals
gen=[]
for r in R:
    if r['n'] in S['Portal lat'] and not re.search(r'Portal|PORTAL|portal ?[12]|2 portal',r['text']): gen.append((r['n'],[r['text'][max(0,m.start()-30):m.end()+30].replace('\n',' ') for m in re.finditer(r'(?i)portal',r['text'])][:1]))
print(len(gen));print(gen[:70])
