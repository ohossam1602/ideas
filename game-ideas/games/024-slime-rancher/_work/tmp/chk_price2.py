import json,re
S=[json.loads(l) for l in open(r'D:/Omar Games/games/024-slime-rancher/_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in S if r['kind']=='negative']
rx=re.compile(r"\bpric(e|es|ed|ing|y)\b|overpric|价格|價格|価格|値段|가격|\bцен[аыуе]\b|precio|preço|\bprix\b|\bPreis\b|\bfiyat|\bcena\b|\bprijs\b",re.I)
h=[r['n'] for r in neg if rx.search(r['text'])]
print('literal price word:',len(h),'first125:',sum(1 for i in h if int(i[1:])<=125))
rx2=re.compile(r"\$ ?\d|\d ?\$|€|£|\bdollars?\b|\bbucks?\b",re.I)
print('sum of money:',sum(1 for r in neg if rx2.search(r['text'])),'either:',sum(1 for r in neg if rx.search(r['text']) or rx2.search(r['text'])))
