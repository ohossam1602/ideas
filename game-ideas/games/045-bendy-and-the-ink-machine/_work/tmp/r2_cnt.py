import json,re,statistics as s
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf8')]; bad=[r for r in R if not r.get('n')]; print('no number',len(bad),[ (r.get('kind'),r.get('refunded'),len(r.get('text',''))) for r in bad][:5]); R=[r for r in R if r.get('n')]
N=[r for r in R if r['n'][0]=='N'];P=[r for r in R if r['n'][0]=='P']
print(len(N),len(P), 'refunded N',sum(r['refunded'] for r in N),'median hours_then N',s.median(r['hours_then'] for r in N if r['hours_then'] is not None))
print('empty text N',sum(not r['text'].strip() for r in N), sum(not r['text'].strip() for r in P))
def c(p):
    p=re.compile(p,re.I); return sum(bool(p.search(r['text'])) for r in N),sum(bool(p.search(r['text'])) for r in P)
for name,p in dict(bioshock='bio ?shock|биошок|生化奇兵|バイオショック|바이오쇼크',cuphead='cup ?head|茶杯头|капхед',outlast='out ?last|逃生|аутласт|아웃라스트',amnesia='amnesia|амнези|失忆症|암네시아',poppy='poppy|поппи|波比',hello='hello ?neigh?bou?r|привет.{0,3}сосед|你好.?邻居|secret neighbo',alien='alien:? ?isolation|异形',friendly='friendly neighbo',little='little nightmares|小小梦魇',boris='boris|борис|鲍里斯|ボリス|보리스|伯里斯|波里斯').items(): print(name,c(p))
pat=re.compile(r"first (ever )?horror|never played a horror|primer juego de (terror|horror)|first time.{0,20}horror",re.I)
for r in R:
    m=pat.search(r['text'])
    if m: print(r['n'],r['text'][max(0,m.start()-60):m.end()+60].replace('\n',' '))
