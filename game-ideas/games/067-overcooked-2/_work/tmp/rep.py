import sys,json
# usage: rep.py file < json list of [old,new]
p='/home/user/gmwork/games/067-overcooked-2/'+sys.argv[1]
t=open(p,encoding='utf8').read()
for a,b in json.load(sys.stdin):
    c=t.count(a)
    if c!=1: print('!! count',c,':',a[:80]); continue
    t=t.replace(a,b)
open(p,'w',encoding='utf8').write(t); print('ok',sys.argv[1],len(t.split()),'words')
