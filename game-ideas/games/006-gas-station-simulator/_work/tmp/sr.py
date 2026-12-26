import io,re
s=io.open('similar_reviews.txt',encoding='utf-8').read()
ids=['2670630','613100','1290000','1190000','2499470','991170','1388870','3565480','1160920','3690030','2709570']
secs=re.split(r'^===== ',s,flags=re.M)
for sec in secs[1:]:
    name=sec.split('\n',1)[0]
    i=re.search(r'\((\d+)\)',name).group(1)
    if i not in ids: continue
    body=sec.split('\n',1)[1]
    revs=re.split(r'\n(?=(?:POS|NEG) \d+ helpful)',body)
    print('#####',name,'n=',len(revs))
    for kind,k in (('POS',3),('NEG',4)):
        c=0
        for r in revs:
            r=r.strip()
            if r.startswith(kind) and len(r)>200:
                print(re.sub(r'\s+',' ',r)[:250]); c+=1
                if c==k: break
