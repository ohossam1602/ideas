# every "..." that is followed by (N12 / P12: is each piece really in that review? translations skipped and listed
import io,re,sys,json,glob
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/002-schedule-i/'
rev={}
for l in io.open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rev[r['n']]=r['text']
def norm(s):
    s=s.lower().replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"')
    s=re.sub(r'\[/?[a-z0-9=*]+\]',' ',s)
    s=re.sub(r'\s+',' ',s)
    return s.strip(' .,!?;:')
skip=[];bad=[];ok=0
for f in sorted(glob.glob(base+'[0-1][0-9]-*.md')):
    name=f.split('/')[-1].split('\\')[-1]
    t=io.open(f,encoding='utf-8').read()
    for m in re.finditer(r'"([^"\n]{3,400})"([^"\n]{0,60}?)\(([NP]\d{1,4})\b([^)]*)\)',t):
        q,mid,rid,tail=m.groups()
        if rid not in rev: bad.append((name,rid,q,'no such review')); continue
        if re.search(r'translat|our words|summed',mid+tail,re.I): skip.append((name,rid,q)); continue
        src=norm(rev[rid])
        parts=[norm(p) for p in re.split(r'\.\.\.|\u2026',q) if norm(p)]
        miss=[p for p in parts if p not in src]
        if miss: bad.append((name,rid,q,'missing: '+' / '.join(miss)))
        else: ok+=1
print('ok',ok,'translated',len(skip),'bad',len(bad))
for b in bad: print('BAD',b[0],b[1],'|',b[2][:90],'|',b[3][:110])
