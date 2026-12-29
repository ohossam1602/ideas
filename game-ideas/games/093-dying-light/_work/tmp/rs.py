import json,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/093-dying-light/_work/reviews/raw.jsonl',encoding='utf-8')]
D={d['n']:re.sub(r'\s+',' ',d['text']) for d in R}
t=D['P900']; i=t.find('18楼'); print('P900',t[i-100:]); print()
t=D['P1011']; print('P1011',len(t)); 
for m in re.finditer('核|轰炸|抗病|抗毒|抗病毒|解药|文件',t): print(m.start(),end=' ')
print(t[3300:])
for name,p in (('hellraid','hellraid|地狱突袭|хел+рейд|ヘルレイド|헬레이드'),('old','hellraid|地狱突袭|хеллрейд'),('raw','х[еэ]л+ ?р[еэ]йд|hell ?raid|地狱(?:突袭|袭击)')):
    for k in 'NP':
        h=[n for n,x in D.items() if n[0]==k and re.search(p,x,re.I)]; print(name,k,len(h),h if k=='N' else h[:3])
