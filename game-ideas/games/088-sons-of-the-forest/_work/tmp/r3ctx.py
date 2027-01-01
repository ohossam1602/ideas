# r3ctx.py N1 "regex" [width]  ; or  r3ctx.py all "regex" width max
import json,re,sys
p='/home/user/gmwork/games/088-sons-of-the-forest/_work/reviews/raw.jsonl'
R=[json.loads(l) for l in open(p)]
args=sys.argv[1:]
i=0
while i<len(args):
    who,pat,w=args[i],args[i+1],int(args[i+2]); i+=3
    print('#####',who,pat)
    c=0
    for r in R:
        if who!='all' and r['n'] not in who.split(','): continue
        t=re.sub(r'\s+',' ',r['text'])
        last=-1
        for m in re.finditer(pat,t,re.I):
            if m.start()<last: continue
            last=m.end()+w
            print(f"{r['n']} {r['date']} {r['hours_then']}h {r['language'][:5]}: …{t[max(0,m.start()-w):m.end()+w]}…"); c+=1
            if c>=(40 if who=='all' else 8): break
        if c>=40: break
