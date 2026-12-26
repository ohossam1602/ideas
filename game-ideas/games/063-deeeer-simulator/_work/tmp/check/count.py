import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def usable(r):
    t=r['text'].strip()
    return len(re.sub(r'[\W\d_]+','',t))>3
neg=[r for r in R if r['kind']=='negative']; pos=[r for r in R if r['kind']=='positive']
def find(S,pat):
    rx=re.compile(pat,re.I)
    return [r for r in S if rx.search(r['text'])]
pats={
 'goat':r'goat|山羊|ヤギ|やぎ|козл|козы|коз[аеу]|염소|cabra|chivo|bode\b|ziege|chèvre|capra',
 'stutter':r'fps|stutter|lag|lags|laggy|lagging|framerate|frame rate|frame drop|frames|freez|卡顿|掉帧|卡死|很卡|太卡|帧数|帧率|ラグ|カクつ|カクカク|フレーム|重い|фпс|лаг|тормоз|фриз|렉|프레임|ruckel|travando|travad|trava\b',
 'price':r'price|expensive|overpriced|\$|dollar|bucks|money|worth|refund|sale|值|价|钱|元|块|打折|史低|高い|値段|価格|セール|円|дорог|цен[аыу]|руб|скидк|деньг|가격|원\b|비싸|돈|할인|preço|caro|dinheiro|precio|dinero|euro|€|teuer|preis|geld|cher\b|prix',
 'dlc':r'\bdlc\b|add-on|addon|追加|ДЛС|длс|디엘씨',
}
for k,p in pats.items():
    n=find(neg,p); q=find(pos,p)
    print(k,'neg',len(n),'pos',len(q))
s=find(neg,pats['stutter'])
late=[r for r in s if r['date']>='2025-01-01']
alln_late=[r for r in neg if r['date']>='2025-01-01']
print('neg usable',sum(1 for r in neg if usable(r)), 'neg usable late', sum(1 for r in alln_late if usable(r)))
print('stutter neg late',len(late),'of',len(alln_late),'before',len(s)-len(late),'of',len(neg)-len(alln_late))
for r in s: print('  ',r['n'],r['date'],r['language'],r['text'][:150].replace('\n',' '))
