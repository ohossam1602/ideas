import json,sys,datetime,re,glob,os,io
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
rows=[json.loads(l) for l in open(r'../reviews/raw.jsonl',encoding='utf-8') if l.strip()]
M={'Jan':1,'Feb':2,'Mar':3,'Apr':4,'May':5,'Jun':6,'Jul':7,'Aug':8,'Sep':9,'Oct':10,'Nov':11,'Dec':12}
have=set()
for r in rows:
    d=datetime.datetime.fromtimestamp(r['date'],datetime.timezone.utc) if isinstance(r['date'],(int,float)) else datetime.datetime.strptime(str(r['date'])[:7],'%Y-%m')
    have.add((d.year,d.month,r['helpful']))
pat=re.compile(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(20\d\d),\s*(\d+)\s+votes')
pat2=re.compile(r'(\d+)\s+votes\s*\((Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(20\d\d)\)')
bad=[];n=0
for f in sorted(glob.glob('../../[01]*.md')):
    t=io.open(f,encoding='utf-8').read()
    for m in pat.finditer(t):
        n+=1
        k=(int(m.group(2)),M[m.group(1)],int(m.group(3)))
        if k not in have: bad.append((os.path.basename(f),m.group(0)))
    for m in pat2.finditer(t):
        n+=1
        k=(int(m.group(3)),M[m.group(2)],int(m.group(1)))
        if k not in have: bad.append((os.path.basename(f),m.group(0)))
print('checked',n,'not matched',len(bad))
for b in bad: print(b)
