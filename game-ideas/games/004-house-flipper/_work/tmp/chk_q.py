import re,sys,glob
sys.stdout.reconfigure(encoding="utf-8")
for f in sorted(glob.glob('[01]*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for q in re.findall(r'"([^"\n]*)"',line):
            s=q.strip()
            parts=[p for p in re.split(r'(?<=[.!?…])\s+(?=[A-ZА-Я0-9\'(])',s) if len(p.split())>=1]
            if len(parts)>=3 and len(s.split())>=8:
                print(f,i,len(parts),s[:300])
