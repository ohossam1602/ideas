import json,collections
d=json.load(open('parts.json',encoding='utf-8'))
groups=['cpus','gpus','mobos','rams','pcCases','storages']
def game(g): return [x for x in d[g].values() if not x.get('isHEMPart')]
tot=0; lv=collections.Counter(); nolv=[]
for g in groups:
    L=game(g); tot+=len(L)
    for x in L:
        l=x.get('level')
        lv[l]+=1
        if not isinstance(l,int) or l<1: nolv.append((g,x['fullName'],l,x.get('inShop')))
print('total',tot,{g:len(game(g)) for g in groups})
print('levels<1 or none:',len(nolv),nolv[:6])
s=lambda a,b: sum(v for k,v in lv.items() if isinstance(k,int) and a<=k<=b)
print('bands 1-12',s(1,12),'13-20',s(13,20),'21-27',s(21,27),'28-34',s(28,34),'L28',lv[28])
print('inShop values',collections.Counter(x.get('inShop') for g in groups for x in game(g)))
G=game('gpus')
# top-level GPUs
for l in (31,32,33,34):
    print('GPU level',l,sorted(set(x['chipset'] for x in G if x.get('level')==l))[:12])
# score estimate per card
def score(x):
    f1=x['GT1SingleCoreClockMultiplier']*x['baseCoreClockFreq']+x['GT1SingleMemClockMultiplier']*x['baseMemClockFreq']+x['GT1SingleBenchmarkAdjustment']
    f2=x['GT2SingleCoreClockMultiplier']*x['baseCoreClockFreq']+x['GT2SingleMemClockMultiplier']*x['baseMemClockFreq']+x['GT2SingleBenchmarkAdjustment']
    return 164/(0.5/f1+0.5/f2)
R=[]
for x in G:
    if x.get('price') and x.get('GT1SingleCoreClockMultiplier') is not None:
        sc=score(x); R.append((x['price']/sc,x['fullName'],x['price'],round(sc),x['level'],x.get('inShop'),x.get('gpuType')))
R.sort()
print('cards',len(R),'price per point min..max',round(R[0][0],4),round(R[-1][0],4))
print('cheapest per point',[ (a[1],a[2],a[3],a[4],a[5]) for a in R[:5]])
print('dearest per point',[ (a[1],a[2],a[3],a[4],a[6]) for a in R[-5:]])
sh=[a for a in R if a[5]=='Yes']
print('in-shop cards',len(sh),'min..max',round(sh[0][0],4),round(sh[-1][0],4))
air=[a for a in sh if a[6]=='Air']
print('air in shop',len(air),round(air[0][0],4),air[0][1:4],round(air[-1][0],4),air[-1][1:4])
import statistics
q=[a[0] for a in air]; print('quartiles',[round(v,4) for v in statistics.quantiles(q,n=10)])
