import json,re
base='/home/user/gmwork/games/098-superliminal/_work/'
rv=[json.loads(l) for l in open(base+'reviews/raw.jsonl',encoding='utf8')]
print(len(rv),sum(d['kind']=='negative' for d in rv))
pats={
'Portal':r'portal|портал|传送门|傳送門|ポータル|포탈|포털|传送枪',
'Stanley':r'stanl|стэнл|стенл|史丹利|史坦利|斯坦利|スタンリー|스탠리',
'Antichamber':r'anti-?chamber|антич[еа]мбер|アンチチェンバー|反室|안티',
'Witness':r'the witness|\bwitness\b|见证者|見證者|ウィットネス|위트니스',
'Talos':r'talos|塔罗斯|塔羅斯|талос|タロス|탈로스',
'Viewfinder':r'viewfinder|取景器|照相|вьюфайндер|뷰파인더',
'Manifold':r'manifold',
'Beginner':r"beginner'?s guide|新手指南|初学者指南",
'MonVal':r'monument valley|纪念碑谷|紀念碑谷|モニュメント|모뉴먼트',
'Gorogoa':r'gorogoa|画中世界|畫中世界',
'Turing':r'turing test|图灵测试|圖靈測試',
'Naiss':r'nais+anc?e?',
'Maquette':r'maquette',
'Looker':r'looker',
}
for k,p in pats.items():
    r=re.compile(p,re.I)
    a=[d['n'] for d in rv if r.search(d['text'] or '')]
    print(k,len(a),sum(x[0]=='N' for x in a),sum(x[0]=='P' for x in a), a if len(a)<8 else '')
r=re.compile(pats['Portal']+'|'+pats['Stanley'],re.I)
print('either pos',sum(1 for d in rv if d['kind']!='negative' and r.search(d['text'] or '')))
for m in ['walk','ходи','走路']:pass
