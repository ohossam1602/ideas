import json,sys,collections as C
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
tot=lambda g,c:1/(0.85/g+0.15/c)
print('GPU sample', json.dumps(G['gpus'][0],ensure_ascii=False)[-420:])
bg=bc=None
print('LEVEL | parts | best new GPU | best new CPU | best total single')
bestg=0;bestc=0;cum=0
for l in range(0,35):
    n=sum(1 for v in G.values() for x in v if x['level']==l); cum+=n
    g=[x for x in G['gpus'] if x['level']==l]; c=[x for x in G['cpus'] if x['level']==l]
    tg=max(g,key=lambda x:x['singleGPUGraphicsScore']) if g else None
    tc=max(c,key=lambda x:x['basicCPUScore']) if c else None
    if tg: bestg=max(bestg,tg['singleGPUGraphicsScore'])
    if tc: bestc=max(bestc,tc['basicCPUScore'])
    print(l,'|',n,cum,'|',(tg['fullName'],tg['singleGPUGraphicsScore'],tg['price'],tg['levelPercentThrough']) if tg else '-','|',(tc['fullName'],tc['basicCPUScore'],tc['price'],tc['levelPercentThrough']) if tc else '-','|',round(tot(bestg,bestc)) if bestg and bestc else '-')
print()
print('CHEAPEST/DEAREST')
for k,v in G.items():
    v2=[x for x in v if x['inShop']=='Yes']
    a=min(v2,key=lambda x:x['price']); b=max(v2,key=lambda x:x['price'])
    print(k,a['fullName'],a['price'],a['level'],'||',b['fullName'],b['price'],b['level'])
# value points per dollar
v=sorted(G['gpus'],key=lambda x:-x['singleGPUGraphicsScore']/x['price'])
print([ (x['fullName'],x['singleGPUGraphicsScore'],x['price'],x['level']) for x in v[:6]])
print([ (x['fullName'],x['singleGPUGraphicsScore'],x['price'],x['level']) for x in v[-4:]])
