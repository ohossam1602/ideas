import json,sys,datetime,re,glob,os,io
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
rows=[json.loads(l) for l in open(r'../reviews/raw.jsonl',encoding='utf-8') if l.strip()]
M={'Jan':1,'Feb':2,'Mar':3,'Apr':4,'May':5,'Jun':6,'Jul':7,'Aug':8,'Sep':9,'Oct':10,'Nov':11,'Dec':12}
def norm(s): return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
R=[]
for r in rows:
    d=datetime.datetime.fromtimestamp(r['date'],datetime.timezone.utc) if isinstance(r['date'],(int,float)) else datetime.datetime.strptime(str(r['date'])[:7],'%Y-%m')
    R.append(((d.year,d.month),norm(r['text']),r['n']))
pat=re.compile(r'"([^"\n]{12,})"[^"\n]{0,30}?\((?:review,\s*)?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(20\d\d)')
n=0;bad=[]
for f in sorted(glob.glob('../../[01]*.md')):
    t=io.open(f,encoding='utf-8').read()
    for m in pat.finditer(t):
        q=norm(m.group(1)); want=(int(m.group(3)),M[m.group(2)])
        parts=[p for p in re.split(r' \.\.\. |\[\.\.\.\]',m.group(1)) if p.strip()]
        hits=[(d,num) for d,x,num in R if all(norm(p) in x for p in parts)]
        if not hits: continue
        n+=1
        if not any(d==want for d,_ in hits): bad.append((os.path.basename(f),m.group(1)[:80],want,[h for h in hits[:3]]))
print('checked',n,'wrong month',len(bad))
for b in bad: print(b)
