import sys,json
# usage: rep.py FILE pairs.json   (list of [old,new]); every old must occur exactly once
f,p=sys.argv[1],sys.argv[2]
t=open(f,encoding="utf-8").read()
bad=0
for old,new in json.load(open(p,encoding="utf-8")):
    c=t.count(old)
    if c!=1:
        bad+=1; print("NOT DONE (%d times): %s"%(c,old[:90])); continue
    t=t.replace(old,new)
open(f,"w",encoding="utf-8",newline="\n").write(t)
print("changed, problems:",bad)
