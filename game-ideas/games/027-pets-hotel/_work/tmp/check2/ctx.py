import json,sys,re,glob,os
sys.stdout.reconfigure(encoding='utf-8')
base=r'D:\Omar Games\games\027-pets-hotel'
R=[json.loads(l) for l in open(base+r'\_work\reviews\raw.jsonl',encoding='utf-8')]+[json.loads(l) for l in open(base+r'\_work\reviews\prologue.jsonl',encoding='utf-8')]
def norm(s): return re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"')).lower()
NT=[(r,norm(r.get('text') or '')) for r in R]
seen=set()
files=sys.argv[1:]
for f in files:
    for ln,line in enumerate(open(os.path.join(base,f),encoding='utf-8'),1):
        for q in re.findall(r'"([^"]{8,300})"',line):
            nq=norm(q).strip(' .!,')
            if len(nq.split())<3 and len(nq)<18: continue
            for r,t in NT:
                i=t.find(nq)
                if i>=0:
                    key=(r.get('n'),nq)
                    if key in seen: break
                    seen.add(key)
                    a=max(0,i-170); b=i+len(nq)+120
                    print(f'{f[:2]}:{ln} {r.get("n")} [{r.get("kind","")[:3]} {r.get("hours_then")}h {r.get("date")[:7]}] <<{q}>> ...{t[a:i]}>>{t[i:i+len(nq)]}<<{t[i+len(nq):b]}')
                    break
