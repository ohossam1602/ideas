import sys,re
base='/home/user/gmwork/games/091-grounded/'
def apply(rows):
    bad=0; n=0; cache={}
    for f,o,w in rows:
        if f not in cache: cache[f]=open(base+f,encoding='utf8').read()
        t=cache[f]; c=t.count(o)
        if c!=1: print('!!',c,f,'|',o[:110]); bad+=1; continue
        cache[f]=t.replace(o,w); n+=1
    for f,t in cache.items(): open(base+f,'w',encoding='utf8').write(t)
    print('done',n,'bad',bad)
