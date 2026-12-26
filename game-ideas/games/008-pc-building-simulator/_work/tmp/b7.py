import json,sys,collections as C
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
allp=[x for v in G.values() for x in v]
per=C.Counter(x['level'] for x in allp)
print('total',len(allp),'per level',[per[l] for l in range(1,35)])
b=lambda lo,hi:sum(per[l] for l in range(lo,hi+1))
print('1-12',b(1,12),'13-20',b(13,20),'21-27',b(21,27),'28-34',b(28,34))
def best(l):
    c=max([x['basicCPUScore'] for x in G['cpus'] if x['level']<=l and x.get('basicCPUScore')] or [0])
    g=max([x['singleGPUGraphicsScore'] for x in G['gpus'] if x['level']<=l and x.get('singleGPUGraphicsScore')] or [0])
    return int(1/(0.85/g+0.15/c))
print('best',{l:best(l) for l in [1,2,3,4,6,7,11,13,18,20,21,25,27,31,33,34]})
bands=[(0,3000),(3000,6000),(6000,9000),(9000,12000),(12000,99999)]
for lo,hi in bands:
    v=[x['price']/x['singleGPUGraphicsScore'] for x in G['gpus'] if x.get('singleGPUGraphicsScore') and lo<=x['singleGPUGraphicsScore']<hi]
    v.sort(); print(lo,hi,len(v),round(v[len(v)//2],3) if v else None, round(sum(v)/len(v),3) if v else None)
print('multi', C.Counter(x.get('multiGPU') for x in G['gpus']))
r=[x['doubleGPUGraphicsScore']/x['singleGPUGraphicsScore'] for x in G['gpus'] if x.get('doubleGPUGraphicsScore') and x.get('singleGPUGraphicsScore') and x.get('multiGPU') in ('SLI','CrossFire')]
print('dual', len(r), round(sum(r)/len(r),2), round(min(r),2), round(max(r),2))
