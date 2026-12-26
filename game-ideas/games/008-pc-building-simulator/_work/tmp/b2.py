import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
def lv(k,pat):
    r=sorted([(x['level'],x['fullName'],x['price']) for x in G[k] if re.search(pat,x['fullName'],re.I)])
    return r
print('razer any', [(k,x['level'],x['fullName']) for k in G for x in G[k] if 'razer' in x['fullName'].lower()][:8])
print('TR2', lv('cpus','29[0-9]{2}[XW]'))
print('gen4', [(x['level'],x['fullName'],x['speed']) for x in sorted(G['storages'],key=lambda x:x['level']) if x['type']=='M2' and x['speed']>=4000][:8])
print('ADATA ssd', lv('storages','ADATA')[:5])
print('Kingston/Seagate FireCuda', lv('storages','FireCuda|Gen4|PCIe')[:4])
s={}
for x in G['rams']:
    s.setdefault(x.get('frequency') or x.get('speed'),[]).append(x['level'])
print('ram speeds first level', {k:min(v) for k,v in sorted(s.items(),key=lambda t:(t[0] or 0))})
print('ram keys', sorted(G['rams'][0].keys()))
print('cooler?', [k for k in o])
print('gpu keys', sorted(G['gpus'][0].keys()))
print('cpu keys', sorted(G['cpus'][0].keys()))
print('case sizes', __import__('collections').Counter(x['caseSize'] for x in G['pcCases']))
print('first full tower', sorted([(x['level'],x['fullName']) for x in G['pcCases'] if x['caseSize']=='Full Tower'])[:3])
print('biggest price case', max(G['pcCases'],key=lambda x:x['price'])['fullName'], max(x['price'] for x in G['pcCases']))
