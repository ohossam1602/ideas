import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
def first(k,pat,field='fullName'):
    r=[x for x in G[k] if re.search(pat,x[field],re.I)]
    if not r: return '%s -'%pat
    m=min(r,key=lambda x:x['level'])
    return f"{pat}: L{m['level']} ({m['fullName']}, {m['price']}$)"
print('GPU', ' | '.join(first('gpus',p) for p in [r'GTX 1050 Ti',r'GTX 1060',r'GTX 1070(?! Ti)',r'GTX 1080(?! Ti)',r'GTX 1080 Ti',r'RX 580',r'Vega 64',r'RTX 2060',r'RTX 2080(?! Ti)',r'RTX 2080 Ti',r'RX 5700 XT',r'RTX 3060',r'RTX 3070',r'RTX 3080(?! Ti)',r'RTX 3090',r'RX 6900']))
print('CPU', ' | '.join(first('cpus',p) for p in [r'i[357]-6\d00',r'i[357]-7\d00',r'i[357]-8\d00',r'i[3579]-9\d00',r'i[3579]-10\d00',r'i[3579]-11\d00',r'Ryzen [357] 1\d00',r'Ryzen [357] 2\d00',r'Ryzen [3579] 3\d00',r'5950X',r'1950X',r'2990WX',r'3990X',r'Celeron',r'Pentium']))
print('BOARD', ' | '.join(first('mobos',p) for p in [r'Z170',r'Z270',r'Z370',r'Z390',r'X370',r'X470',r'X570',r'X399',r'TRX40',r'B550']))
print('MEM rgb', first('rams',r'RGB'), '| first', min((x['level'],x['fullName']) for x in G['rams']))
print('DRIVE', ' | '.join(first('storages',p) for p in [r'HDD|BarraCuda',r'SSD|SU650|SU800',r'M\.2|SX6000|NVMe|EVO',r'Gen4|MP600|AORUS NVMe']))
sk=sorted(G['storages'][0].keys()); print(sk)
print('drive types', sorted({(x.get('type') or x.get('storageType') or x.get('connector') or '?') for x in G['storages']}))
for t in sorted({(x.get('type') or x.get('storageType') or x.get('connector') or '?') for x in G['storages']}):
    r=[x for x in G['storages'] if (x.get('type') or x.get('storageType') or x.get('connector') or '?')==t]
    m=min(r,key=lambda x:x['level']); print('  ',t,'first L',m['level'],m['fullName'],len(r))
print('CASES', ' | '.join(first('pcCases',p) for p in [r'^Razer',r'1000D',r'Obsidian',r'Open Bench',r'OBT',r'Tower 900',r'Core P5',r'H500']))
print('case fields', sorted(G['pcCases'][0].keys()))
