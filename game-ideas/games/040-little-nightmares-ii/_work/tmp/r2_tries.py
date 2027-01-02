import json,re
rows=[json.loads(l) for l in open('/home/user/gmwork/games/040-little-nightmares-ii/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r"((\d{2,3}|ten|fifteen|twenty|thirty|fifty|dozens?|hundred(s)?|countless|million)\+?( (of|or more|or so|plus))?( \w+)? (times|tries|attempts|deaths|retries))|([几数]?十[几多]?|[二三四五六七八九两]十|上百|百|几百|\d{2,3}|无数)[来多几余]?(次|遍|回|把)|(\d{2,3}|десят\w+|сто)[- ]?(раз|попыт|смерт)|\d{2,3}[ -]?(mal|fois|veces|vezes|kez|kere|回|번|volte|razy)",re.I)
h=[r for r in rows if r['n'].startswith('N') and rx.search(r['text'])]
print(len(h))
for r in h:
    t=' '.join(r['text'].split()); m=rx.search(t)
    print(r['n'],'|',t[max(0,m.start()-45):m.end()+30])
