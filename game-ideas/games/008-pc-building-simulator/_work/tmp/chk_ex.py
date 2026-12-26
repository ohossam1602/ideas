import json,re
d=json.load(open('parts.json',encoding='utf-8'))
def find(g,pat):
    r=[(x['level'],x['fullName']) for x in d[g].values() if not x.get('isHEMPart') and re.search(pat,x['fullName'],re.I)]
    return sorted(r)[:4], len(r)
tests=[('pcCases','NZXT.*S340',5),('pcCases','S340.*Razer',6),('pcCases','In ?Win A1',6),('pcCases','1000D',8),('pcCases','SEKIRA 500X',8),('pcCases','Open Benchtable',9),('pcCases','Observatory',12),('pcCases','O11D XL|O11 Dynamic XL',14),('pcCases','Define R5',19),('pcCases','H500(?!i)',26),('pcCases','Dark Base Pro 900',26),('pcCases','DG-77',28),('pcCases','ENYO',30),('pcCases','Tristellar',30),('pcCases','NR200P',32),
('cpus','G3900',1),('cpus','6700K',2),('cpus','1800X',7),('cpus','8700K',15),('cpus','9900K$',20),('cpus','1950X',22),('cpus','2990WX',28),('cpus','Ryzen [579] \d{4}',None),('cpus','5950X',33),('cpus','i[3579]-11',34),('cpus','i[3579]-10\d\d\d[KF]?',31),
('mobos','AB350M-Gaming 3',7),('mobos','Z270',7),('mobos','TUF Z370-PRO',15),('mobos','Z270X-Gaming 8',19),('mobos','Rampage VI Extreme',25),('mobos','X570 AORUS (PRO|MASTER)',30),('mobos','TRX40 Taichi',31),
('rams','MOTIV8OR|Motiv8or',1),('rams','FORTIS',2),('rams','Premier',2),('rams','Ripjaws V',7),('rams','Fury RGB',12),('rams','Trident Z RGB',13),('rams','Viper LED',21),('rams','SPECTRIX D80',23),
('storages','Mortoni',1),('storages','SU650',4),('storages','SX6000',12),('storages','VPN100',17),('storages','VP4100',17),('storages','AORUS.*Gen4',22),('storages','MP500',29),
('gpus','1050 ?Ti',1),('gpus','GTX 1060',6),('gpus','GTX 1070(?! ?Ti)',11),('gpus','GTX 1080(?! ?Ti)',13),('gpus','RX 580',14),('gpus','Vega 64',17),('gpus','1080 ?Ti',21),('gpus','RTX 2060',22),('gpus','RTX 2070',23),('gpus','RTX 2080(?! ?Ti)',25),('gpus','RTX 2080 ?Ti',27),('gpus','RTX 30[678]0',31),('gpus','RTX 3090',32),('gpus','RX (6800|6900)',33)]
for g,pat,claim in tests:
    r,n=find(g,pat)
    low=r[0][0] if r else None
    flag='' if claim is None or low==claim else '   <-- manual says %s'%claim
    print(g,pat,'| lowest',r[:2],'n=%d'%n,flag)
