import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r"lag|stutter|fps|frame|performance|optimi|optimz|choppy|jitter|freez|slow ?down|hitch|卡(?!通|牌|片)|掉帧|帧|优化|優化|頓|カク|処理落ち|重(い|く|すぎ)|フレーム|렉|프레임|최적화|버벅|끊|лаг|тормоз|фпс|фриз|оптимиз|просадк|ralent|saccad|ruckel|ruckl|tirones|travand|travad|scatt|klat|zacin|kasma|donma",re.I)
neg=[r for r in rows if r['n'].startswith('N') and r.get('text','').strip()]
print('neg with text',len(neg))
hits=[r for r in neg if rx.search(r['text'])]
print('hits',len(hits))
for r in hits:
    t=r['text'].replace('\n',' ')
    ms=[m for m in rx.finditer(t)]
    out=[]
    for m in ms[:3]:
        s=max(0,m.start()-60); out.append(t[s:m.end()+60])
    print(r['n'],r['date'],'|',' ... '.join(out))
