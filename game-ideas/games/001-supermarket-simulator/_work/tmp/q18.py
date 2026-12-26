exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r"\bbirds?\b|birdsong|pájaro|passarin|oiseau|vogel|vögel|птиц|鸟|鳥|kuş ses"
p=re.compile(rx,re.I)
for r in R:
    m=p.search(r['text'])
    if m: print(r['n'],r['text'][max(0,m.start()-60):m.end()+60].replace('\n',' '))
for i in ['P902','N955']:
    t=N[i]['text'].replace('\n',' '); j=t.lower().find('original'); print(i,t[max(0,j-200):j+200])
