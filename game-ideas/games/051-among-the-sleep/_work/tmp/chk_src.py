import re
src=open('12-sources.md',encoding='utf-8').read()+open('images/index.md',encoding='utf-8').read()
seen=[]
for l in open('_work/requests.tsv',encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>=3 and p[1]=='OK':
        u=p[2]
        if u in seen or re.search(r'\.(jpg|jpeg|png|webp|gif)(\?|$)',u,re.I) or 'appreviews' in u or 'akamai' in u: continue
        seen.append(u)
def norm(u): return re.sub(r'^https?://(www\.)?','',u).rstrip('/')
miss=[u for u in seen if norm(u) not in src.replace('https://','').replace('http://','').replace('www.','')]
print(len(seen),len(miss))
for u in miss[:60]: print(u[:150])
