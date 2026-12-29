import json,sys,re
D={x['n']:x for x in json.load(open(__file__.rsplit('/',1)[0]+'/all.json'))}
if len(sys.argv)>2 and sys.argv[1]=='-l':
    for n in sys.argv[2:]:
        x=D[n]; print(n,x['date'][:7],round(x['hours_then'] or 0,1),x['language'],x['helpful'],len(x['text']))
else:
    # q.py N12 "regex" width
    x=D[sys.argv[1]]; r=sys.argv[2]; w=int(sys.argv[3]) if len(sys.argv)>3 else 200
    for m in list(re.finditer(r,x['text'],re.I))[:4]: print(sys.argv[1],'…',x['text'][max(0,m.start()-w):m.end()+w].replace('\n',' '),'…')
