import json, re, sys, io, random
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
root = sys.argv[1]
R = [json.loads(l) for l in open(root + '/_work/reviews/raw.jsonl', encoding='utf-8') if l.strip()]
want = [(244,None,'japanese'),(20,14,'chin'),(3,None,'chin'),(23,None,'chin'),(90,None,'chin'),(55,129,'chin'),(2,202,'german'),(126,27,'chin'),(5,None,'french'),(30,None,'chin'),(1,None,'chin'),(49,None,'chin')]
keys = {244:'ワイン|赤ワイン|煮込', 20:'菜谱|食谱', 3:'教程|教学', 23:'主厨|洗', 90:'砧板|菜板', 55:'洗', 2:'Entspann|Arbeit', 126:'米其林|预制', 5:'sauvegard', 30:'钱|经验', 1:'走', 49:'DLC|本体|标准'}
for h, hp, lang in want:
    c = [r for r in R if abs(r['hours_then']-h) < 0.6 and r['language'].lower().find(lang[:4] if lang!='chin' else 'chin')>=0 and (hp is None or r['helpful']==hp)]
    if lang=='chin': c = [r for r in R if abs(r['hours_then']-h) < 0.6 and 'chin' in r['language'] and (hp is None or r['helpful']==hp)]
    c2 = [r for r in c if re.search(keys[h], r['text'])] or c
    print('=== h=%s hp=%s %s: %d candidates' % (h, hp, lang, len(c)))
    for r in c2[:2]:
        t = r['text']
        m = re.search(keys[h], t)
        s = max(0, (m.start() if m else 0) - 120)
        print(r['n'], r['kind'], r['hours_then'], r['helpful'], len(t), '::', t[s:s+260].replace('\n',' '))
