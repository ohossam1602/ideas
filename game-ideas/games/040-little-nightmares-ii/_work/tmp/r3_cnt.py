import re,json
l=[x for x in open('09-what-players-disliked.md',encoding='utf-8') if x.startswith('(Counted again')][0]
parts=re.split(r'\*\*Not in the table:\*\*',l)
tab=parts[0]; rest=parts[1]
U=set()
for seg in re.split(r'(?<=\d)\. ',tab):
    ids=re.findall(r'[NP]\d+',seg); print(seg[:25],len(ids),len(set(ids)),sum(i[0]=='N' for i in ids)); U|=set(ids)
print('table',len(U),sum(i[0]=='N' for i in U))
segs=rest.split(';')
A=set(U)
for s in segs:
    ids=set(re.findall(r'[NP]\d+',s)); print(s[:60],len(ids),sum(i[0]=='N' for i in ids)); A|=ids; print('  union',len(A),sum(i[0]=='N' for i in A))
rows=[json.loads(x) for x in open('_work/reviews/raw.jsonl',encoding='utf-8')]
print(len(rows),sum(r['n'][0]=='N' for r in rows))
for r in sorted(rows,key=lambda r:-r['helpful'])[:6]: print(r['n'],r['helpful'])
for r in sorted([r for r in rows if r['n'][0]=='P'],key=lambda r:-r['helpful'])[:8]: print(r['n'],r['helpful'])
rx=re.compile(r'loop|ring of|circle|cycl|轮回|循环|輪迴|ループ|루프|순환|зацикл|петл|цикл|boucle|bucle|schleife|zeitschleife|ciclo|döngü|pętl',re.I)
h=[r for r in rows if rx.search(r['text'])]
print('loop hits',len(h),[r['n'] for r in h])
