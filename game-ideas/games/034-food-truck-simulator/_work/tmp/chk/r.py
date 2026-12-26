import json,sys,re,statistics,os
P=r'D:/Omar Games/games/034-food-truck-simulator/_work/reviews/raw.jsonl'
R=[json.loads(l) for l in open(P,encoding='utf-8')]
D={r['n']:r for r in R}
