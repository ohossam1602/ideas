import json, random, re, sys
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open('_work/tmp/parts.json', encoding='utf-8'))
s = open('02-content.md', encoding='utf-8').read()
sec = s[s.index('### The six groups in full'):s.index('### The other groups')]
for g in ['cpus', 'gpus', 'mobos']:
    L = [v for v in d[g].values() if not v.get('isHEMPart')]
    miss = [(v['partName'], v['level'], v['price']) for v in L if f"{v['partName']} ({v['level']}; {v['price']})" not in sec]
    print(g, len(L), 'not found as name (level; price):', len(miss), miss[:5])
# every level/price pair of cases and drives counted
for g in ['pcCases', 'storages']:
    L = [v for v in d[g].values() if not v.get('isHEMPart')]
    print(g, len(L), sorted(v['price'] for v in L)[:3], L[0].keys() if False else '')
