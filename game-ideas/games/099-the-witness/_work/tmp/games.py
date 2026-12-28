import json,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')]
G={'The Talos Principle':r'talos|塔洛斯|塔罗斯|タロス|талос|탈로스','Braid':r'braid|时空幻境|時空幻境|ブレイド|брейд|브레이드','Portal':r'\bportal|传送门|傳送門|ポータル|портал|포탈|포털','Myst / Riven':r'\bmyst(?!er|if|iq|ic)|riven\b|神秘岛|ミスト|мист\b|미스트','The Looker':r'the looker|\blooker\b','Outer Wilds':r'outer ?wilds|星际拓荒|星際拓荒|アウターワイルズ','Antichamber':r'anti-?chamber','Baba Is You':r'baba','Obra Dinn':r'obra dinn|奥伯拉丁|オブラ','Dark Souls':r'dark souls|黑魂|ダークソウル|дарк соу|\bsouls\b','Sudoku':r'sudoku|数独|судоку|스도쿠','Tunic':r'\btunic','Superliminal':r'superliminal|超阈限|суперлиминал','Lingo':r'\blingo\b','Order of the Sinking Star':r'sinking star|沉星','Stanley Parable':r'stanley','Taiji':r'\btaiji\b','Monument Valley':r'monument valley|纪念碑谷','Quern':r'quern','Firewatch':r'firewatch','Manifold Garden':r'manifold','Blue Prince':r'blue prince','Animal Well':r'animal well','Viewfinder':r'viewfinder','Turing Test':r'turing test','Fez':r'\bfez\b','The Room':r'the room\b','Minesweeper':r'minesweep','Lorelei':r'lorelei','Cocoon':r'cocoon','Stephen':r"stephen's sausage|sausage roll"}
for g,p in G.items():
    c={'negative':0,'positive':0}
    for d in R:
        if re.search(p,d['text'],re.I): c[d['kind']]+=1
    print(g,sum(c.values()),c)
import statistics
for k in('negative','positive'):
    h=[d['hours_then'] for d in R if d['kind']==k]; print(k,statistics.median(h),max(h))
    from collections import Counter
    print(Counter(d['language'] for d in R if d['kind']==k).most_common(20), sum(d['refunded'] for d in R if d['kind']==k), sum(d['free'] for d in R if d['kind']==k))
    print(sorted(((d['helpful'],d['n']) for d in R if d['kind']==k),reverse=True)[:6])
    print(R[0].keys())
