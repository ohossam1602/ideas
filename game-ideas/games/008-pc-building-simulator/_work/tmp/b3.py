import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
o=json.load(open('parts.json',encoding='utf-8'))
G={k:[x for x in o[k].values() if not x.get('isHEMPart')] for k in ('cpus','gpus','mobos','rams','pcCases','storages')}
def f(k,pat):
    r=[x for x in G[k] if re.search(pat,x['fullName'],re.I)]
    if not r: print(k,pat,'-'); return
    lv=sorted({x['level'] for x in r}); m=min(r,key=lambda x:x['level'])
    print(f"{pat}: levels {lv[:6]} first {m['fullName']} {m['price']}$ n={len(r)}")
for p in [r'In Win.*A1|InWin.*A1','1000D','SEKIRA 500X','Open Bench','Observatory','O11 Dynamic XL','Define R5','H500','Dark Base Pro 900','DG-77','ENYO','Tristellar','NR200']: f('pcCases',p)
for p in ['9900K','7980XE','2990WX','Ryzen [3579].* 3[0-9]{3}','5950X','1800X','Threadripper','i9-7900X']: f('cpus',p)
for p in ['AB350M-Gaming 3','Z270X-Gaming 8','X570 AORUS PRO','Rampage VI Extreme','X570 AORUS MASTER','TRX40 Taichi']: f('mobos',p)
for p in ['FORTIS','Premier','Ripjaws V','Trident Z RGB','Viper','D80']: f('rams',p)
for p in ['SU650','SX6000','VPN100','AORUS NVMe','MP500']: f('storages',p)
for p in ['1050 Ti','1070(?! Ti)','2060(?! S)','2070(?! S)','2080(?! (Ti|S))','2080 Ti','3080 Ti','3090','6900','3060','RTX 30','RX 6[89]00']: f('gpus',p)
print(len(G['cpus']),len(G['gpus']),len(G['mobos']),len(G['rams']),len(G['pcCases']),len(G['storages']))
print('price ranges', {k:(min(x['price'] for x in v),max(x['price'] for x in v)) for k,v in G.items()})
ex=[x for x in G['gpus'] if x['price']>=1900]; print('dear gpus',[(x['fullName'],x['price'],x['level']) for x in ex][:5])
print('sell ratio', sorted({round(x['sellPrice']/x['price'],2) for v in G.values() for x in v if x['price']})[:10])
