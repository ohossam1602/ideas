import json,re
B='/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl'
rows=[r for r in (json.loads(l) for l in open(B,encoding='utf-8')) if r.get('n','').startswith('P')]
fp=re.compile(r"对象|對象|印象|想象|想像|国际象棋|象棋|现象|現象|抽象|形象|景象|迹象|具象|气象|万象")
ex=re.compile(r"elephant|elefant|éléphant|слон|Лапк|cutie|큐티|코끼리|ゾウ|キューティ|słoni|\bfil(i|in|e|e?)\b|Fanti|heffalump|象|小可爱",re.I)
for r in rows:
    t=fp.sub('__',re.sub(r'\s+',' ',r['text'])); m=ex.search(t)
    if m: print(r['n'],t[max(0,m.start()-45):m.end()+55])
