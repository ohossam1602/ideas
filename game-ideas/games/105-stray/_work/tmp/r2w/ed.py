import sys
class F:
    def __init__(s,f): s.f=f; s.t=open(f,encoding='utf8').read(); s.err=0
    def r(s,a,b):
        n=s.t.count(a)
        if n!=1: print('!!',s.f,n,a[:90]); s.err+=1; return
        s.t=s.t.replace(a,b)
    def cut(s,a,b,new,incl=False):  # from start marker a up to (not incl.) marker b
        i=s.t.find(a); j=s.t.find(b,i+1)
        if i<0 or j<0 or s.t.count(a)!=1: print('!! cut',s.f,a[:60],b[:60]); s.err+=1; return
        s.t=s.t[:i]+new+s.t[j:]
    def save(s): open(s.f,'w',encoding='utf8').write(s.t); print(s.f,len(s.t.split()),'words, errors',s.err)
