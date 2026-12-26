import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
c=[x for x in o['cpus'].values() if not x.get('isHEMPart') and 'Ryzen 5 Quad Core 1400' in x['fullName']] or [x for x in o['cpus'].values() if '1400' in x['fullName']]
print(json.dumps(c[0]))
g=[x for x in o['gpus'].values() if not x.get('isHEMPart') and x['chipset'].endswith('1070') ] if 'chipset' in o['gpus']['AMD Radeon RX Vega 64'] else []
g=g or [x for x in o['gpus'].values() if 'GTX 1070' in x['fullName'] and 'Ti' not in x['fullName']]
print(json.dumps(g[0])[:1500])
a=(open('calc_code.js',encoding='utf-8').read())
i=a.find('function getSystemScore'); print(a[i:i+700])
for fn in ['function getCPUScore','function getGPUScore','function getGraphicsScore','function calculateCPUScore','function getWattage','function getTotalWattage']:
    i=a.find(fn)
    if i>=0: print(a[i:i+600]); print('---')
