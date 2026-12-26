import json,re,sys,glob,os
sys.stdout.reconfigure(encoding='utf-8')
rep=open(r'D:\Omar Games\checks\027-2.md',encoding='utf-8').read()
base=r'D:\Omar Games\games\027-pets-hotel'
def n(s): return re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"')).lower()
corpus=[]
for f in glob.glob(base+r'\*.md')+[base+r'\images\index.md']:
    corpus.append((os.path.basename(f),n(open(f,encoding='utf-8').read())))
for f in ['raw.jsonl','prologue.jsonl']:
    for i,l in enumerate(open(base+r'\_work\reviews'+'\\'+f,encoding='utf-8')):
        r=json.loads(l); corpus.append((f+':'+str(r.get('n',i)),n(r['text'])))
for f in glob.glob(base+r'\_work\pages\*.txt'):
    corpus.append((os.path.basename(f)[:30],n(open(f,encoding='utf-8',errors='replace').read())))
for q in re.findall(r'"([^"]{6,400})"',rep):
    nq=n(q).strip(' .,')
    w=[c for c,t in corpus if nq in t]
    print(('OK ' if w else '?? ')+q[:80]+'  <- '+', '.join(w[:3]))
