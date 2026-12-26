import json,sys,collections as C,statistics as S
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
r=[x['partRankingScore']/x['singleGPUGraphicsScore'] for x in G['gpus']]; print('gpu rank/score',min(r),max(r),S.mean(r))
r=[x['partRankingScore']/x['basicCPUScore'] for x in G['cpus']]; print('cpu rank/score',min(r),max(r),S.mean(r))
# dual gain
r=[(x['doubleGPUGraphicsScore']/x['singleGPUGraphicsScore'],x['fullName']) for x in G['gpus'] if x.get('doubleGPUGraphicsScore')]
print('dual gain',min(r),max(r),S.mean([a for a,b in r]),len(r)); print(C.Counter(x['multiGPU'] for x in G['gpus']))
def cpu(x,f=None,ch=None,ms=None):
    f=f or x['frequency']; return int((x['coreClockMultiplier']*f+x['memChannelsMultiplier']*ch+x['memClockMultiplier']*ms+x['finalAdjustment'])*298)
def gpu(x,c=0,m=0):
    f1=x['GT1SingleCoreClockMultiplier']*(x['baseCoreClockFreq']+c)+x['GT1SingleMemClockMultiplier']*(x['baseMemClockFreq']+m)+x['GT1SingleBenchmarkAdjustment']
    f2=x['GT2SingleCoreClockMultiplier']*(x['baseCoreClockFreq']+c)+x['GT2SingleMemClockMultiplier']*(x['baseMemClockFreq']+m)+x['GT2SingleBenchmarkAdjustment']
    return int(164/(0.5/f1+0.5/f2))
tot=lambda g,c:int(1/(0.85/g+0.15/c))
def find(k,n): return [x for x in G[k] if n in x['fullName']][0]
for n in ('Ryzen 5 Quad Core 1400','Core i7-8700K','Threadripper Sixteen Core 1950X','Core i5-7400'):
    x=find('cpus',n); print(n,'basic',x['basicCPUScore'],x['frequency'],x['defaultMemorySpeed'],x['maxMemoryChannels'],[ (ch,ms,cpu(x,None,ch,ms)) for ch,ms in ((1,2133),(2,2133),(2,2666),(2,3200),(4,2666)) if ch<=x['maxMemoryChannels']],'OC +500',cpu(x,x['frequency']+500,2,2666))
for n in ('GTX 1050 Ti GAMING','EVGA GeForce GTX 1070 GAMING','GTX 1080 GAMING','RTX 2080 Ti'):
    x=find('gpus',n); print(x['fullName'],x['singleGPUGraphicsScore'],x['baseCoreClockFreq'],x['baseMemClockFreq'],'calc',gpu(x),'+100 core',gpu(x,100),'+100 mem',gpu(x,0,100))
c=find('cpus','Core i7-8700K'); g=find('gpus','EVGA GeForce GTX 1070 GAMING')
print('system',tot(g['singleGPUGraphicsScore'],c['basicCPUScore']),'weak cpu',tot(g['singleGPUGraphicsScore'],879))
# share of parts by level
lv=[x['level'] for v in G.values() for x in v]; n=len(lv)
for a,b in ((0,6),(0,12),(13,20),(21,27),(28,34),(31,34)): print(a,b,sum(a<=l<=b for l in lv),round(100*sum(a<=l<=b for l in lv)/n,1))
print('gpus by lvl12',sum(x['level']<=12 for x in G['gpus']),'cpus',sum(x['level']<=12 for x in G['cpus']))
print('price per point', [(l,round(S.mean([x['price']/x['singleGPUGraphicsScore'] for x in G['gpus'] if a<=x['singleGPUGraphicsScore']<b]),4)) for l,a,b in (('<3000',0,3000),('3-6k',3000,6000),('6-9k',6000,9000),('9-12k',9000,12000),('12k+',12000,99999))])
