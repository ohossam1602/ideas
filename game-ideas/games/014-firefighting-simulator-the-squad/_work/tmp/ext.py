import re,json,sys
B='D:/Omar Games/games/014-firefighting-simulator-the-squad/'
rows={r['n']:r for r in (json.loads(l) for l in open(B+'_work/reviews/raw.jsonl',encoding='utf-8'))}
c=json.load(open('cited.json'))
lines={}
import glob,os
for f in glob.glob(B+'*.md'):
    lines[os.path.basename(f)[:2]]=open(f,encoding='utf-8').read().split('\n')
stop=set('about which there their would could should review reviews player players games firefighting calls after before other while where'.split())
def snip(k):
    r=rows[k]; t=re.sub(r'\s+',' ',r['text']).strip()
    if len(t)<=420: return t
    kw=set()
    for f,i in c[k]:
        kw|={w.lower()[:6] for w in re.findall(r'[A-Za-z]{5,}',lines[f][i-1])}-{s[:6] for s in stop}
    low=t.lower(); hits=[]
    for a in range(0,len(t),100):
        win=low[a:a+260]; s=sum(1 for w in kw if w in win)
        hits.append((s,-a,a))
    hits.sort(reverse=True)
    if not hits or hits[0][0]==0 or len(re.findall(r'[A-Za-z]',t))<len(t)*0.4: return t[:420]+' […]'
    out=[t[:110]]; used=[]
    for s,_,a in hits:
        if s==0 or len(used)>=2: break
        if any(abs(a-u)<260 for u in used) or a<60: continue
        used.append(a)
    for a in sorted(used): out.append(t[a:a+260])
    if not used: out=[t[:420]]
    return ' […] '.join(out)
order=sorted(c,key=lambda k:(c[k][0][0],c[k][0][1]))
batch=int(sys.argv[1]); size=0; b=1
for k in order:
    s=f"{k} [{','.join(f'{f}:{i}' for f,i in c[k][:5])}]{' DEV' if rows[k].get('developer_answer') else ''} {snip(k)}\n"
    if size+len(s)>26000: b+=1; size=0
    size+=len(s)
    if b==batch: sys.stdout.write(s)
print('--- batch',batch,'of; total batches so far',b)
