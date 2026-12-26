import re, sys
from pathlib import Path
fd = Path(sys.argv[1])
def norm(s):
    s = s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('…','...')
    return re.sub(r'\s+',' ',s)
pages = {p.name: norm(p.read_text('utf-8','replace')) for p in (fd/'_work'/'pages').glob('*.txt')}
low = {k: v.lower() for k,v in pages.items()}
seen=set()
for md in ['03','04','08','09','10','11','01','05','06','07','00']:
    f = next(fd.glob(md+'-*.md'))
    t = norm(f.read_text('utf-8'))
    for q in re.findall(r'"([^"]{8,220})"', t):
        k=q.lower().strip(' .,;:')
        if len(k.split())<2 or k in seen: continue
        seen.add(k)
        for name, v in low.items():
            if 'wikipedia' in name and md=='10': pass
            i = v.find(k)
            if i<0: continue
            s = pages[name]
            a = max(s.rfind('. ', 0, i), s.rfind('! ',0,i), s.rfind('? ',0,i))
            a = i-160 if a<0 or i-a>170 else a+2
            m = re.search(r'[.!?]( |$)', s[i+len(k):i+len(k)+200])
            b = i+len(k)+(m.end() if m else 150)
            ctx = s[max(0,a):b]
            if len(ctx.strip(' .')) <= len(k)+12: break   # the quote is the whole sentence
            print(f"{md} [{name[:28]}] <<{q[:80]}>> :: {ctx[:330]}")
            break
