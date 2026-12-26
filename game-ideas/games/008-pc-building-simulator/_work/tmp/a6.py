import json,sys,collections as C,re
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
def f(k,*w):
    r=[x for x in G[k] if all(re.search(a,x['fullName'],re.I) for a in w)]
    print(k,w,'->',[(x['fullName'],'L',x['level'],x.get('levelPercentThrough'),'$',x['price']) for x in r[:9]],len(r))
f('pcCases',r'win A1'); f('pcCases','S340'); f('pcCases','1000D'); f('pcCases','500X'); f('pcCases','Open Bench'); f('pcCases','Observatory')
f('pcCases','O11'); f('pcCases','Define R5'); f('pcCases','H500'); f('pcCases','Dark Base'); f('pcCases','DG-77'); f('pcCases','ENYO'); f('pcCases','Tristellar'); f('pcCases','NR200')
f('mobos','AB350M'); f('mobos','Z270X'); f('mobos','X570 AORUS'); f('mobos','Rampage'); f('mobos','TRX40')
f('rams','FORTIS'); f('rams','Premier'); f('rams','Ripjaws'); f('rams','Trident Z RGB'); f('rams','Viper'); f('rams','D80')
f('storages','SU650'); f('storages','SX6000'); f('storages','VPN100'); f('storages','AORUS'); f('storages','MP500')
f('gpus','3090'); f('gpus','6900'); f('gpus','3080 Ti'); f('gpus','1070 GAMING'); f('gpus','Vega 64 ')
print('first RGB mem', sorted({(x['level']) for x in G['rams'] if 'RGB' in x['fullName']})[:6])
print('first M.2', sorted([(x['level'],x['fullName']) for x in G['storages'] if 'M.2' in json.dumps(x)])[:4])
print('storage keys', list(G['storages'][0].keys()))
print('case keys', list(G['pcCases'][0].keys()))
