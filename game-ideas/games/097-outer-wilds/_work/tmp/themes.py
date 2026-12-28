import json,re,random
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf8')]
T={
'curiosity/knowledge as progress':r'curios|knowledge|好奇|知识|求知|любопыт|любозн|знани|conocimiento|conhecimento|connaissance|好奇心|知識|知的|호기심|지식|Neugier|Wissen|merak|conoscenza',
'music':r'music|soundtrack|\bost\b|\bbgm\b|banjo|音乐|配乐|班卓|原声|музык|саундтрек|músic|musique|bande.?son|banda sonora|trilha|サントラ|音楽|음악|musik|colonna|müzi',
'play once / wish to forget':r'forget|erase|wipe my|first time again|for the first time|only (?:be )?(?:play|experience)(?:ed)? (?:it )?once|play it once|amnes|alzheimer|失忆|忘记|忘掉|一次性|只能玩一|一生.{0,4}一次|стереть|забыть|olvidar|esquecer|oublier|borrar(?:me)? la|memória|記憶(?:を)?(?:消|失)|기억을|vergessen|unutup|dimentic|scordar',
'go in blind':r'blind|spoil|剧透|攻略|спойл|ciegas|às cegas|aveugle|ネタバレ|스포|nothing about|look (?:anything )?up',
'story/mystery/lore':r'\bstory|\blore\b|mystery|narrat|剧情|故事|叙事|谜|сюжет|истори|тайн|загад|histori|misteri|histoire|mystère|ストーリー|物語|謎|스토리|geschichte|hikaye|storia',
'ending moved / cried':r'\bcry|\bcried|tears|sobb|泪|哭|плак|слез|llor|chor(?:ei|ar|o\b)|pleur|泣|울었|눈물|weinen|geweint|piang|lacrim',
'atmosphere: awe, fear, loneliness':r'\bfear|scary|terrif|\bawe\b|lonel|dread|恐惧|孤独|害怕|敬畏|страх|страш|одиноч|miedo|soledad|medo\b|solidão|peur\b|effray|恐怖|孤独|怖|공포|무서|angst|korku|paura',
'look / art':r'visual|graphic|art ?style|beautiful(?:ly)? (?:crafted|world|game|scen)|stunning|美术|画风|画面|画质|график|визуал|арт|gráfic|estétic|graphi|グラフィ|그래픽|grafik|grafica',
'physics / living system':r'physic|gravity|orbit|物理|引力|重力|轨道|физик|гравитац|орбит|física|gravedad|gravidade|physique|gravité|물리|중력|physik|schwerkraft|fisica|fizik',
'ship log':r'ship.?s? ?log|\blog\b|journal|日志|журнал|registro|bitácora|diário|航行記録|일지|logbuch',
'add-on praised':r'\bdlc|echoes of|眼之回响|длс|дополнен|回响',
'controls take time (in positives)':r'control|操作|手感|управлен|manejo|controles|pilotage|commandes|操縦|조작|steuerung|kontrol',
'motion sickness (in positives)':r'motion ?sick|nause|晕|укачив|тошн|mareo|marear|enjoo|酔い|멀미|übelkeit',
'best game ever':r'best game|favou?rite game|masterpiece|神作|第九艺术|шедевр|лучш(?:ая|ей|их) игр|obra maestra|obra.?prima|mejor(?:es)? juego|melhor(?:es)? jogo|chef.?d.?(?:œ|oe)uvre|meilleur jeu|神ゲー|명작|meisterwerk|capolavoro',
'help / comfort in hard times':r'depress|grief|anxi|hard(?:est)? times|lowest point|healing|治愈|抑郁|депресс|depresi|depress|ansiedad|dépression|saved my life|changed my life|life.?chang',
}
random.seed(7)
pos=[r for r in rows if r['n'][0]=='P']; neg=[r for r in rows if r['n'][0]=='N']
import sys
show=len(sys.argv)>1
for k,p in T.items():
    c=re.compile(p,re.I)
    hp=[r for r in pos if c.search(r['text'])]; hn=[r for r in neg if c.search(r['text'])]
    print('##',k,len(hp),'of',len(pos),'| neg',len(hn))
    if show:
        for r in random.sample(hp,10):
            m=c.search(r['text']); t=re.sub(r'\s+',' ',r['text'][max(0,m.start()-60):m.end()+70]); print('   ',r['n'],t)
