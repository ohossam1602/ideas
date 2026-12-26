# usage: find.py REGEX [maxlen] : prints sentences of all collected reviews that match
import json,re,sys
R=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
pat=re.compile(r'[^.\n!?。！？]*(?:'+sys.argv[2]+r')[^.\n!?。！？]*',re.I)
mx=int(sys.argv[3]) if len(sys.argv)>3 else 260
lim=int(sys.argv[4]) if len(sys.argv)>4 else 80
c=0
for r in R:
    for m in pat.finditer(r['text']):
        s=m.group(0).strip()
        if len(s)>6:
            print(r['n'] or '-',r['date'],'h%.0f'%((r.get('hours_then') or 0)),'+%s'%r.get('helpful'),'|',s[:mx]); c+=1
            if c>=lim: sys.exit()
