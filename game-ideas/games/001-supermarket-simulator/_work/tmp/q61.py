exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r'parod|knock.?off|brand|пароди|бренд|паро|商标|品牌|山寨|パロディ|ブランド|패러디|브랜드|marken|marque|marca|marki'
m=[(r['n'],r['kind']) for r in R if re.search(rx,r['text'],re.I)]
print(len(m))
for n,k in m:
    t=N[n]['text'].replace('\n',' '); mm=re.search(rx,t,re.I); print(n,'|',t[max(0,mm.start()-60):mm.end()+50])
