import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'physics|physic |\bthrow(n|ing|s)?\b(?! in)(?! up)|knock(ed|ing|s)? (over|down|off)|push(ing)? (things|objects|chairs|boxes|furniture)|bump(ed|ing)? into|(can|cannot|can\'t) (be )?(push|throw|move|drop|interact)',re.I)
for r in R:
    n=r.get('n','')
    if not n: continue
    t=r['text'].replace('\n',' ')
    for m in rx.finditer(t):
        print(n,r['language'][:3],'|',t[max(0,m.start()-100):m.end()+100]); break
