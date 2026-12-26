exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r'penn|\bcent|céntimo|centavo|centime|копе|硬币|硬幣|1円|セント|kuruş'
p=re.compile(rx,re.I)
for r in R:
    m=p.search(r['text'])
    if m: print(r['n'],r['text'][max(0,m.start()-70):m.end()+50].replace('\n',' '))
