exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r"\bbat\b|baseball|\bbeat|smack|whack|bonk|\bhit\b|punch|бит[ауойы]|бейсбол|изби|ударить|\bбить|лупи|\bbate\b|taco|golpe|pegar|\bbater\b|porrada|batte|frapp|tabass|schläg|prügel|verhau|棒球|球棒|打人|打他|打顾客|殴|叩|バット|sopa|beyzbol|döv|bije|pałk|몽둥이|때리"
p=re.compile(rx,re.I)
hits=[r for r in R if r['kind']=='positive' and p.search(r['text'])]
print(len(hits)); 
for r in hits:
    m=p.search(r['text']); print(r['n'],r['text'][max(0,m.start()-30):m.end()+30].replace('\n',' '))
