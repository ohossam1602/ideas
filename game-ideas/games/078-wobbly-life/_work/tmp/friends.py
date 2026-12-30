import re,sys
sys.path.insert(0,'/home/user/gmwork/games/078-wobbly-life/_work/tmp')
from pos import T,P
rx=T['friends'] if 'friends' in T else None
old=re.compile(rx,re.I)
new=rx.replace(r"\bSO\b|","")
new=re.compile(new,re.I)
so=re.compile(r"\bSO\b (and|&)|[Mm]y SO\b")
a=[d for d in P if old.search(d['text'])]
b=[d for d in P if new.search(d['text']) or so.search(d['text'])]
print(len(a),len(b))
for d in b:
    t=' '.join(d['text'].split()); m=new.search(t) or so.search(t)
    s=max(0,m.start()-35); print(d['n']+':',t[s:m.end()+30])
