import json,re,sys
R={}
for line in open(sys.argv[1],encoding="utf-8"):
    d=json.loads(line); R[d["n"]]=d
claims=[
("P869",r"sensitiv"),("P119",r"63"),("P189",r"mittlere"),("P252",r"137"),("P579",r"20"),("P835",r"第一|评委|风格"),
("P234",r"вод|разниц|season|сезон"),("N214",r"minute|faster|creative|free"),("P822",r"overw|перезап|save"),("P874",r"30 ?min|half an hour|半"),
("P436",r"cooling|chiller|99|60 ?h|sixty|money doesn"),("P304",r"盖|lid"),("N286",r"100|чайник|kettle"),("N166",r"brick|ace|perfect|every assignment"),
("P81",r"冬"),("P742",r"tutorial|decor"),("P140",r"Shark"),("P699",r"19"),("P300",r"remap|key|left"),("P618",r"moose"),("P308",r"64|小时"),("P859",r"25"),("P703",r"80多|全成就"),
("P721",r"coffee"),("P191",r"mead"),("P257",r"16"),("P508",r"."),("P438",r"competition|Moor"),("P278",r"hybrid"),
]
for n,p in claims:
    d=R[n]; t=d["text"]
    ms=list(re.finditer(p,t,re.I))[:2]
    ctx=" ... ".join(t[max(0,m.start()-130):m.end()+130].replace("\n"," / ") for m in ms)
    print(n,d["date"],d["language"],"then",d["hours_then"],"total",d["hours_total"],"helpful",d["helpful"],"::",ctx[:560] if ctx else "NO MATCH: "+t[:200].replace("\n"," "))
