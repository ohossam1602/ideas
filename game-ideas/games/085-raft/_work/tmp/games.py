import json,re
R=[json.loads(l) for l in open('/home/user/gmwork/games/085-raft/_work/reviews/raw.jsonl',encoding='utf-8')]
P={'Minecraft':r'minecraft|майнкрафт|我的世界|麦块|麥塊|麥快|マインクラフト|マイクラ|마인크래프트|\bMC\b|майнк',
'Subnautica':r'subnautica|сабнавтик|субнавтик|深海迷航|美丽水世界|美麗水世界|サブノーティカ|서브노티카|сабнатик',
'The Forest':r'\bthe forest\b|《?森林》?|sons of the forest|더 ?포레스트|ザ・?フォレスト',
"Don't Starve":r"don.?t starve|饥荒|飢荒|донт старв|돈 ?스타브",
'ARK':r'\bARK\b|\bArk\b|方舟|\bарк\b',
'Stranded Deep':r'stranded deep|荒岛求生|荒島求生',
'Sea of Thieves':r'sea of thieves|盗贼之海|盜賊之海',
'Rust':r'\bRust\b|\bRUST\b|腐蚀|\bраст\b',
'Terraria':r'terraria|泰拉瑞亚|泰拉瑞亞|террари',
'Valheim':r'valheim|英灵神殿|валхейм|вальхейм',
'Scrap Mechanic':r'scrap mechanic|废品机械师',
'7 Days':r'7 ?days|7 ?dtd|七日杀|7日杀|七日殺|7 дней|7 дейс',
'Satisfactory':r'satisfactory|幸福工厂',
'Grounded':r'\bgrounded\b|禁闭求生',
'Sunkenland':r'sunkenland|沉没之地','Astroneer':r'astroneer|异星探险家','Green Hell':r'green hell|绿色地狱','Enshrouded':r'enshrouded|雾锁王国','Waterworld':r'water ?world|未来水世界|водный мир|水世界','Flotsam':r'flotsam','Life of Pi':r'life of pi|少年派|жизнь пи','Skyblock':r'sky ?block|скайблок|空岛'}
for k,p in P.items():
    f=0 if k in('ARK','Rust','Minecraft') else re.I
    h=[]
    for r in R:
        if not r['n']: continue
        t=r['text']
        m=re.search(p,t,f) or (k=='Minecraft' and re.search(r'minecraft|майнкрафт',t,re.I))
        if m: h.append(r['n'])
    print(k,len(h),h if len(h)<=16 else '')
