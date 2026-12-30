import json,re,glob
R={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): R[r['n']]=re.sub(r'\s+',' ',r['text'])
man=' '.join(open(f,encoding='utf-8').read() for f in glob.glob('[01]*.md'))
cited=set(re.findall(r'\b[NP]\d{1,4}\b',man))
rx=re.compile(r'monkey|baboon|gravity|magnet|cactus|hose\b|sickle|plant|frog|mole\b|moles|train|dinosaur|pirate|balloon|piano|guitar|cassette|disco|opera|cloud|dungeon|knight|wizard|slide|sled|skat|laser|cannon|bees?\b|wasp|bull\b|robot|猴|狒狒|重力|磁铁|仙人掌|镰刀|水管|植物|青蛙|鼹鼠|火车|恐龙|海盗|气球|钢琴|吉他|磁带|迪斯科|蹦迪|云朵|地牢|骑士|法师|魔法师|滑冰|滑雪|雪橇|激光|蜜蜂|黄蜂|机器人|乐器|唱片|音符|摩天轮|时钟|钟楼|毛毛虫|蜘蛛|海底|潜水|обезьян|магнит|кактус|лягуш|крот|поезд|пират|пианин|кассет|диско|рыцар|магi|осы|пчел|паук|gravité|singe|aimant|affe\b|magnet|Imán|mono\b|abeja|топор|蚯蚓|蜗牛|乌龟|章鱼',re.I)
k=0
for n,t in R.items():
    if n in cited: continue
    ms=list(rx.finditer(t))
    if not ms: continue
    k+=1
    spans=[];last=-999
    for m in ms:
        if m.start()-last<110: continue
        last=m.start(); spans.append(t[max(0,m.start()-55):m.end()+70])
        if len(spans)>=3: break
    print(n,' // '.join(spans))
print(k)
