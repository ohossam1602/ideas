import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
print('2066 cpus', sorted({(x['level'],x['fullName']) for x in G['cpus'] if str(x.get('cpuSocket','')).find('2066')>=0})[:6])
print('X299', sorted([(x['level'],x['fullName']) for x in G['mobos'] if 'X299' in x['fullName']])[:4])
print('super', sorted({x['level'] for x in G['gpus'] if 'SUPER' in x['fullName'].upper() and 'RTX 20' in x['fullName']})[:5])
print('printed cases lv26-27', [x['fullName'] for x in G['pcCases'] if x['level'] in (26,27)][:12])
