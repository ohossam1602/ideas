import json,sys,re
rs={json.loads(l)["n"]:json.loads(l) for l in open(sys.argv[1],encoding="utf-8")}
for a in sys.argv[2:]:
    n,pat=a.split("=",1); t=rs[n]["text"]
    for m in re.finditer(pat,t,re.I): print(n,rs[n]["date"],rs[n]["language"],"|",t[max(0,m.start()-500):m.end()+700].replace("\n"," "),"\n")
