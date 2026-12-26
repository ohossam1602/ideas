import json,sys,collections as C
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
print({k:len(v) for k,v in G.items()}, sum(len(v) for v in G.values()))
print('gpu keys',list(G['gpus'][0].keys()))
for k,v in G.items():
    pr=[x['price'] for x in v]; lv=[x['level'] for x in v]
    r=C.Counter(round(x['sellPrice']/x['price'],2) if x['price'] else None for x in v)
    print(k,'price',min(pr),max(pr),'level',min(lv),max(lv),'sell ratio',r.most_common(4),'inShop',C.Counter(x['inShop'] for x in v))
    print('   makers',C.Counter(x['manufacturer'] for x in v).most_common())
    print('   percent',sorted(C.Counter(x['levelPercentThrough'] for x in v).items(),key=lambda t:-t[1])[:12])
print('cases size',C.Counter(x['caseSize'] for x in G['pcCases']), 'open',C.Counter(x['isOpenBench'] for x in G['pcCases']),'dlc',C.Counter(x.get('isDlc') for x in G['pcCases']),'psu',C.Counter(x['psuSize'] for x in G['pcCases']))
print('not in shop', [x['fullName'] for v in G.values() for x in v if x['inShop']!='Yes'])
print('mobo sizes',C.Counter(x['motherboardSize'] for x in G['mobos']),C.Counter(x['cpuSocket'] for x in G['mobos']))
print('ram',C.Counter((x['ramType']) for x in G['rams']),C.Counter(x['totalSizeGB'] for x in G['rams']),sorted(C.Counter(x['frequency'] for x in G['rams']).items()))
print('storage',C.Counter(x['type'] for x in G['storages']),sorted(C.Counter(x['sizeGB'] for x in G['storages']).items()))
print('sockets cpu',C.Counter(x['cpuSocket'] for x in G['cpus']))
print('gpu type',C.Counter(x['gpuType'] for x in G['gpus']))
L=C.defaultdict(lambda:C.Counter())
for k,v in G.items():
    for x in v: L[x['level']][k]+=1
for l in sorted(L): print(l,sum(L[l].values()),dict(L[l]))
