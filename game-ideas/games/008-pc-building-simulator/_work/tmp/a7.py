import json,sys,collections as C
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
print('CASES by level: maker + cheapest example')
for l in range(1,35):
    out=[]
    for k,lab in (('mobos','board'),('rams','mem'),('pcCases','case'),('storages','drive')):
        v=[x for x in G[k] if x['level']==l]
        if v:
            c=C.Counter(x['manufacturer'] if 'manufacturer' in x else x['fullName'].split()[0] for x in v)
            out.append(f"{lab} {len(v)}: "+', '.join(f'{a} {b}' for a,b in c.most_common(5)))
    print(l,' | '.join(out))
print({k:list(v[0].keys()) for k,v in G.items()})
print('dlc cases', C.Counter(x['fullName'].split()[0] for x in G['pcCases'] if x.get('isDlc')), [x['fullName'] for x in G['pcCases'] if x.get('isDlc')][:12])
print('radiator/fan fields', {k:G['pcCases'][5][k] for k in G['pcCases'][5] if 'adi' in k or 'an' in k})
print('mem speeds first level', sorted({(x.get('frequency') or x.get('speed') or 0): min(y['level'] for y in G['rams'] if (y.get('frequency') or y.get('speed') or 0)==(x.get('frequency') or x.get('speed') or 0)) for x in G['rams']}.items()))
print('drive size first level', sorted({x.get('size') or x.get('capacity'):0 for x in G['storages']}.items(), key=lambda t:str(t)))
