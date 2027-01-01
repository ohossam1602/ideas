import json,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
G={'The Forest / first game (words)':r"the forest 1|first (game|one|part|forest)|original|predecessor|prequel|перв(ая|ой|ую|ом|ый)|1편|전작|一代|前作|第一部|ilk oyun|erste[nrs]? teil|premier (opus|jeu|volet)|primer (juego|parte)|primeir[oa]|pierwsz|森林1|森林一|forest 1",
'Green Hell':r'green ?hell|绿色地狱|грин хелл|그린 ?헬|グリーンヘル',
'Subnautica':r'subnaut|сабнавт|深海迷航|서브노|サブノーティカ',
'Valheim':r'valheim|вальхейм|英灵神殿|발헤임','Rust':r'\brust\b|раст\b|腐蚀','ARK':r'\bark\b(?!:? ?☐)|方舟|арк\b','Conan Exiles':r'conan|流放者柯南',
'Minecraft':r'mine ?craft|майнкрафт|我的世界|마인크래프트|マイクラ|マインクラフト|майн\b','Grounded':r'gr?ounded|gorunded|禁闭求生','7 Days to Die':r'7 ?days|seven days|七日杀|7 дней','Enshrouded':r'enshrouded|雾锁','Project Zomboid':r'zomboid|僵毁|зомбоид',
'The Long Dark':r'long ?dark|漫漫长夜','Far Cry':r'far ?cry|孤岛惊魂','Stranded Deep':r'stranded','Raft':r'\braft\b(?!s)|木筏求生','Palworld':r'palworld|幻兽|палворлд','No Man\'s Sky':r"no man'?s",'Resident Evil':r'resident|生化危机|резидент','DayZ':r'dayz|дейз','Dying Light':r'dying light|消逝的光芒','Once Human':r'once human|七日世界','Lethal Company/Phasmo':r'lethal|phasmo','Dark Souls/Elden':r'souls|elden','Lost (series)':r'\bLOST\b'}
for k,p in G.items():
    rx=re.compile(p,0 if k.startswith('Lost') else re.I)
    n=[r['n'] for r in rows if rx.search(r['text'])]
    print(k,len(n),'N',sum(x[0]=='N' for x in n),'P',sum(x[0]=='P' for x in n),n[:18] if len(n)<60 else '')
