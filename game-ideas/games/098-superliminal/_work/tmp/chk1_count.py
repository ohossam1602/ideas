import re,json
base='/home/user/gmwork/games/098-superliminal/'
R=[json.loads(l) for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8')]
R=[d for d in R if d.get('n')]
def c(name,rx):
    r=re.compile(rx,re.I); b=[d['n'] for d in R if d['kind']=='negative' and r.search(d['text'] or '')]; g=[d['n'] for d in R if d['kind']!='negative' and r.search(d['text'] or '')]
    print(f"{name:28} all {len(b)+len(g)} neg {len(b)} pos {len(g)}", (b+g)[:14] if len(b+g)<16 else '')
print(len(R))
c('Portal','portal|传送门|傳送門|портал|ポータル|포탈|포털')
c('Portal latin','\\bportal')
c('Stanley','stanl[ey]+|史丹利|斯坦利|史坦利|стэнли|стенли|スタンリー|스탠리|parable')
c('Antichamber','anti-?chamber|антикамера|アンチチェンバー|안티챔버')
c('Witness','the witness|见证者|見證者')
c('Talos','talos|塔罗斯|塔洛斯')
c('Manifold','manifold')
c('Viewfinder','view ?finder|取景器')
c('Beginners','beginner.?s guide|新手指南|初学者指南')
c('Gorogoa','gorogoa|画中世界|畫中世界')
c('Monument','monument|纪念碑谷|紀念碑谷')
c('Turing','turing|图灵')
c('Quantum Con','quantum con')
c('Entropy','entropy c')
c('QUBE','q\\.?u\\.?b\\.?e')
c('Naissance','naissance'); c('Looker','the looker'); c('Maquette','maquette')
c('sick','sick|nause|晕|暈|眩|тошн|укачи|酔|멀미|vertig|mareo|migrain|headache|enjoo|mide bulan|头疼|头痛|dizz|puk|vomit|übel|nausé|nudności|нудит')
c('music','music|soundtrack|\\bost\\b|音乐|音樂|配乐|配樂|музык|саунд|音楽|음악|música|musique|müzik|musik|bgm')
c('extinguisher','extinguisher|灭火器|滅火器|огнетуш|消火器|소화기')
import collections
print(collections.Counter((d['date'][:7]) for d in R if d['date'][:7] in('2024-09','2025-10','2021-02','2021-07')))
