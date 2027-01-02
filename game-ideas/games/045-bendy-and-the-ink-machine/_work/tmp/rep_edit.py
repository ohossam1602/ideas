import sys,importlib.util
b='/home/user/gmwork/games/045-bendy-and-the-ink-machine/'
def run(fn,eds):
    t=open(b+fn,encoding='utf-8').read(); bad=0
    for o,n in eds:
        c=t.count(o)
        if c!=1: print('!!',fn,c,'x',o[:90]); bad+=1; continue
        t=t.replace(o,n)
    open(b+fn,'w',encoding='utf-8').write(t); print(fn,len(eds)-bad,'of',len(eds))
s=importlib.util.spec_from_file_location('e',sys.argv[1]); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
for fn,eds in m.E.items(): run(fn,eds)
