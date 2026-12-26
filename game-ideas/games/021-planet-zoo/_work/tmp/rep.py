import sys
sys.stdout.reconfigure(encoding="utf-8")
f,p=sys.argv[1],sys.argv[2]
t=open(f,encoding="utf-8").read(); bad=0
blocks=open(p,encoding="utf-8").read().split("\n=====\n")
for b in blocks:
    if not b.strip(): continue
    old,new=b.split("\n-----\n") if "\n-----\n" in b else (b.replace("\n-----",""),"")
    old=old.strip("\n"); new=new.strip("\n")
    c=t.count(old)
    if c!=1: bad+=1; print("COUNT",c,"|",old[:90])
    else: t=t.replace(old,new)
open(f,"w",encoding="utf-8",newline="\n").write(t)
print("blocks",len([b for b in blocks if b.strip()]),"problems:",bad)
