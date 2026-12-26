import json,re
sound=r"(shudder|sound|noise|hear |Geräusch|bruit|sonido|ruido|barulho|som |звук|音|声|소리|ses )"
mach=r"(bucket|machine|dispenser|slosh|Eimer|Maschine|seau|cubo|balde|máquina|ведр|автомат|バケツ|機械|桶|机器|양동이|기계|kova|makine)"
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); t=d['text']
    for m in re.finditer(sound,t,re.I):
        a=max(0,m.start()-80); seg=t[a:m.end()+80]
        if re.search(mach,seg,re.I):
            print(d['n'], seg.replace('\n',' ')[:200]); break
