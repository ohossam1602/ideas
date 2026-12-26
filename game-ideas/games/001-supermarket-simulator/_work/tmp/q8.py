exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r"stream|youtube|youtuber|twitch|vtuber|стрим|ютуб|实况|實況|直播|配信|実況|yayıncı|yayınc|squeezie|alanzoka|zackscottgames|gronkh|rubius|auronplay"
p=re.compile(rx,re.I)
for k in ('positive','negative'):
    hits=[r for r in R if r['kind']==k and p.search(r['text'])]
    print(k,len(hits), ' '.join(r['n'] for r in hits))
