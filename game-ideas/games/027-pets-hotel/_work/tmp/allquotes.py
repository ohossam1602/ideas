import sys,re,json,glob,os
sys.stdout.reconfigure(encoding='utf-8')
D=sys.argv[1]
def n(t):
    t=t.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\u00a0',' ').replace('\u2026','...').replace('*','').replace('_','')
    return re.sub(r'\s+',' ',t).lower()
src=[]
for l in open(D+'/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); src.append((('P' if r['kind']=='positive' else 'N')+str(r['n']),n(r['text'])))
for f in glob.glob(D+'/_work/pages/*.txt')+glob.glob(D+'/_work/steam/*.md'):
    src.append((os.path.basename(f),n(open(f,encoding='utf-8',errors='replace').read())))
tot=0;bad=0
for f in sorted(glob.glob(D+'/*.md')):
    t=open(f,encoding='utf-8').read()
    for m in re.finditer(r'"([^"\n]{6,400})"',t):
        q=m.group(1); k=n(q).strip(' .,!?')
        if len(k.split())<3: continue
        tot+=1
        hit=[a for a,s in src if k in s]
        if not hit:
            bad+=1; print(os.path.basename(f)[:2],'line',t[:m.start()].count('\n')+1,'|',q[:170])
print(tot,'quotes;',bad,'not found word for word')
