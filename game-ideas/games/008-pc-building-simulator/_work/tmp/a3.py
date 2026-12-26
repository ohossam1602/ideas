import json,sys,collections as C
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
print('CHIPSETS')
D=C.defaultdict(list)
for x in G['gpus']: D[x['chipset']].append(x)
rows=[]
for ch,v in D.items():
    s=[x['singleGPUGraphicsScore'] for x in v]; p=[x['price'] for x in v]; l=[x['level'] for x in v]; w=[x['wattage'] for x in v]
    rows.append((min(s),ch,len(v),min(l),max(l),min(p),max(p),min(s),max(s),min(w),max(w)))
for r in sorted(rows): print(r[1],'| n',r[2],'| lvl',r[3],'-',r[4],'| $',r[5],'-',r[6],'| pts',r[7],'-',r[8],'| W',r[9],'-',r[10])
print(len(rows))
print('CPUS')
for s in ('LGA 1151 (Skylake)','LGA 1151 (Kaby Lake)','LGA 1151 (Coffee Lake)','LGA 2066','LGA 1200','AM4','TR4','sTRX4'):
    v=sorted([x for x in G['cpus'] if x['cpuSocket']==s],key=lambda x:(x['level'],x['price']))
    print(s,len(v)); print('; '.join(f"{x['partName']} L{x['level']} ${x['price']} {x['basicCPUScore']}p {x['wattage']}W" for x in v))
