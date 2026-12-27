# smp.py subject n|p count width : a repeatable random sample (seed 103) of the hits of cnt.py
import json,re,sys,random
sys.argv,a=[sys.argv[0],'x'],sys.argv[1:]
exec(open('cnt.py').read().split("def c(")[0])
k=[x for x in P if x.startswith(a[0])][0]; p=P[k]
if len(a)>4: p=a[4]
h=[x for x in r if x['kind'][0]==a[1] and re.search(p,x['text'],re.I)]
random.seed(103); random.shuffle(h); w=int(a[3])
print('###',k,a[1],len(h))
for x in h[:int(a[2])]:
    m=re.search(p,x['text'],re.I); print(x['n'],'|',x['text'][max(0,m.start()-w):m.end()+w].replace('\n',' '))
