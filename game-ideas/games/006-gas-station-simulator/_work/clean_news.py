import re
t=open('steam/news.md',encoding='utf-8').read()
i=t.index('## Texts (long ones shortened)')
parts=re.split(r'\n### (?=\d{4}-\d\d-\d\d  )',t[i:])[1:]
seen={}
out=[]
drop=re.compile(r'(\[img src|^-{5,}|^Check out the prequel|^Cook, serve, manage|^Want more capybaras|^Hey,? (Gas )?Jockeys|^Check Our Demo|^Hey, bouncers|wishlist|^https?://\S+$|Discord|Follow us|Twitter|Facebook|Instagram|TikTok|YouTube|DRAGO entertainment$|^See you)',re.I)
for n,p in reversed(list(enumerate(parts))):
    head,_,body=p.partition('\n')
    ls=[]
    for l in body.splitlines():
        l=l.strip()
        if not l or drop.search(l) and len(l)<260: continue
        if seen.get(l,0)>=2: continue
        seen[l]=seen.get(l,0)+1
        ls.append(l)
    out.append(f'### [{n}] {head}\n'+'\n'.join(ls))
open('news_clean.txt','w',encoding='utf-8',newline='\n').write('\n\n'.join(out))
print(sum(len(o) for o in out), len(out))
