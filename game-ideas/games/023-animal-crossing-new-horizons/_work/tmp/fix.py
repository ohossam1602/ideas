import sys,json
def fix(path,reps):
    t=open(path,encoding='utf-8').read()
    for a,b in reps:
        assert a in t, ('MISSING',a[:70])
        t=t.replace(a,b)
    open(path,'w',encoding='utf-8',newline='\n').write(t)
