import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
P=[r for r in R if r.get('n','').startswith('P')]; N=[r for r in R if r.get('n','').startswith('N')]
print('texts P',len(P),'N',len(N))
def c(name,rx,ret=False):
    x=re.compile(rx,re.I)
    p=[r['n'] for r in P if x.search(r['text'])]; n=[r['n'] for r in N if x.search(r['text'])]
    print(f'{name}: P {len(p)}  N {len(n)}  total {len(p)+len(n)}')
    return p,n
# Blue Knees in any spelling / language
bk=r'blue[ \-_]?knee|blueknee|blue kn|blue nees|blueknes|blu[ \-]?knee|син\w* колен|колен\w* син|синеколен|голуб\w* колен|blau\w* kni|rodillas? azul|joelhos? azu|mavi ?diz|niebieski\w* kolan|sine kol|青膝|蓝膝|藍膝|蓝色.{0,3}膝|藍色.{0,3}膝|블루 ?니|파란 ?무릎|genoux? bleu|ginocchi\w+ blu|сині\w* колін|\bbk\b|knees'
bp,bn=c('Blue Knees any form',bk)
vp,vn=c('Visage',r'visage|визаж|비사지|ヴィサージュ')
pp,pn=c('P.T. / Silent Hills teaser',r'(?<![\w.])p\.\s?t\.(?![\w])|(?<![\w])P\.?T(?=[\s,.)!?:;]|$)|silent hills|playable teaser')
c('P.T. case-sensitive',r'(?-i:(?<![\w])(P\.T\.?|PT)(?![\w]))|silent hills|playable teaser')
u=set(vp)|set(pp); print('Visage or PT positive (ci)',len(u))
pt2=set(r['n'] for r in P if re.search(r'(?<![\w])(P\.T\.?|PT)(?![\w])',r['text']) or re.search(r'silent hills|playable teaser',r['text'],re.I))
pn2=set(r['n'] for r in N if re.search(r'(?<![\w])(P\.T\.?|PT)(?![\w])',r['text']) or re.search(r'silent hills|playable teaser',r['text'],re.I))
print('PT case-sensitive: P',len(pt2),'N',len(pn2))
print('Visage or PT: P',len(set(vp)|pt2),'N',len(set(vn)|pn2),'sum',len(set(vp)|pt2)+len(set(vn)|pn2))
