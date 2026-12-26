import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
for k,p in [('pcCases','O11'),('pcCases','NZXT H500'),('pcCases','S340'),('cpus','9400|9600K|9700K')]:
    print(p,[(x['fullName'],x['level']) for x in G[k] if re.search(p,x['fullName'],re.I)][:6])
