import re,sys
t=open('steam/news.md',encoding='utf-8').read()
i=t.index('## Texts (long ones shortened)')
parts=re.split(r'\n### (?=\d{4}-\d\d-\d\d  )',t[i:])[1:]
for n,p in enumerate(parts):
    head,_,body=p.partition('\n')
    print(n,head[:80],len(body),'CUT' if len(body)>=3495 else '')
