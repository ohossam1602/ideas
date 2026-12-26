import re,sys,io,os
base=sys.argv[1]
t=io.open(os.path.join(base,'news_clean.txt'),encoding='utf-8').read()
parts=re.split(r'(?m)^(?=### \[\d+\])',t)
d={}
for p in parts:
    m=re.match(r'### \[(\d+)\] (\d{4}-\d\d-\d\d)\s+(.*)',p)
    if m: d[int(m.group(1))]=(m.group(3).strip(),p.strip())
r=io.open(os.path.join(base,'news_rest.txt'),encoding='utf-8').read()
rd={}
for p in re.split(r'(?m)^(?=### )',r):
    if p.startswith('### '):
        h,_,b=p.partition('\n'); rd[h[4:].strip()]=b.strip()
drop=re.compile(r'giveaway|stream|follow us|discord|wishlist|stay tuned|cheers|see you|bundle|gas jockeys!$|thank you for|community manager|enjoy the ride|let us know in the comments|best regards',re.I)
for a in sys.argv[2:]:
    if '-' in a:
        x,y=map(int,a.split('-')); L=range(x,y-1,-1)
    else: L=[int(a)]
    for n in L:
        if n not in d: print('?? ',n); continue
        title,body=d[n]
        ls=[l for l in body.splitlines() if not (drop.search(l) and len(l)<260)]
        print('\n'.join(ls))
        if title in rd: print('  >>REST>>', rd[title])
        print()
