import json,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/087-the-forest/_work/reviews/raw.jsonl')]
T={'Sons of the Forest':r"sons? of the forest|\bsotf\b|森林之子|сын\w* леса",'Green Hell':r'green ?hell|绿色地狱','Valheim':r'valheim|英灵神殿|вальхейм','Subnautica':r'subnautica|深海迷航|сабнавтик','7 Days to Die':r'7 ?days|7dtd|7 ?d2d|七日杀|7日杀|7 дней|7 ways to die|seven days','The Long Dark':r'long dark|漫漫长夜','ARK':r'\bark\b|方舟','Rust':r'\brust\b|腐蚀|раст[еа]?\b','Minecraft':r'minecraft|我的世界|майнкрафт|マイクラ|마인크래프트|\bMC\b','Stranded Deep':r'stranded deep|荒岛求生|深海搁浅',"Don't Starve":r"don.?t starve|饥荒|飢荒",'Raft':r'\braft\b'}
RB=re.compile(r'(build|big|large|the|my|our|a|house ?boat|bugged) raft|raft\b',re.I)
for k,p in T.items():
    h=[r['n'] for r in R if re.search(p,r['text'],re.I)]
    print(k,len(h),h if len(h)<48 else '')
