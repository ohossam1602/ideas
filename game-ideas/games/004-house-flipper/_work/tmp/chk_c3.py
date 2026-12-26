import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('D:/Omar Games/games/004-house-flipper/_work/reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(r"(run(s|ning)? out of|ran out of) (jobs?|houses?|content|things|missions?|orders?|stuff)|(no|not any) more (jobs?|houses?|missions?|orders?|emails?)|(jobs?|houses?|missions?|orders?|content) (runs? out|ran out|dr(y|ies|ied) up|ends?|finish(es|ed)?)\b|once (you('ve)?|u) (have |'ve )?(finish|complete|done|sold)\w* (all|every|the)|(finish|complet)\w+ all (the |of the )?(jobs|missions|orders|houses)|nothing (left )?to do|kinda ends|just ends|做完(所有|全部)?(任务|订单|工作)|没有(任务|订单|房子)了|зака\w* (законч|кончил)|зада\w+ (законч|кончил)|прош[её]л все (задан|заказ|миссии)",re.I)
for kind in ('negative','positive'):
    hits=[r['n'] for r in rows if r['kind']==kind and p.search(r['text'])]
    print(kind,len(hits)); print(' '.join(hits[:80]))
