import json,re
R=[json.loads(l) for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl',encoding='utf8')]
R=[(d['n'],re.sub(r'\s+',' ',d['text'] or '')) for d in R if d['n']]
P={'Forest':r'the forest|sons of the forest|\bSOTF\b|森林|ザ・フォレスト|\bforest\b','Subnautica':r'subnautica|深海迷航|сабнавт|sabnaut|サブノーティカ','Minecraft':r'minecraft|我的世界|麦块|майнкрафт|マイクラ|マインクラフト|当个创世神','Souls':r'sekiro|dark ?souls|elden|只狼|老头环|黑魂|艾尔登|魂类|дарк соул|секиро','Ark':r'\bark\b|方舟|\bарк\b','Valheim':r'valheim|英灵神殿|вальхейм','Raft':r'\braft\b|木筏','7DtD':r'7 ?days|7dtd|七日杀|7日杀','Grounded2':r'grounded ?2|grounded two|禁闭求生2|二代','riding ark':r'(\bark\b|方舟).{0,200}(ride|riding|骑|mount)|(ride|riding|骑|mount).{0,200}(\bark\b|方舟)'}
for k,p in P.items():
    h=[n for n,t in R if re.search(p,t,re.I)]
    print(k,len(h),h[:12] if k=='riding ark' else '')
