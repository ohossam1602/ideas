import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
en=[r for r in R if r['kind']=='negative' and r['language']=='english' and len(r['text'].split())>=2]
rx=re.compile(r"crash|black screen|launch|boot|freez|loading|start ?up|(won.?t|does ?n.?t|will not|can.?t|cannot|would ?n.?t) (even )?(start|open|run|load|play|work)|not (starting|opening|launching|working)|gibberish|compatib",re.I)
for lab,lo,hi in [('<=2019','0','2020'),('>=2020','2020','3000')]:
    s=[r for r in en if lo<=r['date'][:4]<hi]; n=[r for r in s if rx.search(r['text'])]
    print(lab,len(n),len(s),round(100*len(n)/len(s),1))
    if lab=='>=2020': print([r['n'] for r in n])
