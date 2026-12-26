import io,json,re,glob,os
rv={}
for l in io.open('_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d['text']
files=sorted(glob.glob('0[0-7]*.md'))+sorted(glob.glob('11*.md'))
TOK=re.compile(r'picture|\.jpg|guide|wiki|patch|update|hot ?fix|store|steam|news|developer|devlog|diary|announce|review|player|hltb|deku|metacritic|report|espi|ebi|achievement|screenshot|techraptor|ladiesgamers|heypoorplayer|trailer|post\b|press|http|0[89]-\d|\b[NP]\d{1,4}\b|devs|interview|cubed3|gaming|tropes',re.I)
def nums(s):
    s=re.sub(r'\b[NP]\d{1,4}(-[NP]?\d{1,4})?\b',' ',s)
    s=re.sub(r'\b\d{3}-[a-z][a-z0-9-]+\.jpg',' ',s)
    s=re.sub(r'pictures? (\d{3}((, | and | to |-)\d{3})*)',' ',s)
    s=re.sub(r'\b20[12]\d(-\d\d(-\d\d)?)?\b',' ',s)
    s=re.sub(r'\b(0[89]|1[01])-\d{1,2}(, ?\d{1,2})*\b',' ',s)
    s=re.sub(r'^\s*(#+\s*)?\d+\.\s',' ',s)
    s=re.sub(r'^\|\s*\d+\s*\|',' ',s)
    s=re.sub(r'\b\d{1,2} (January|February|March|April|May|June|July|August|September|October|November|December)\b',' ',s)
    return re.findall(r'\$?\d+(?:[.,]\d+)*%?',s)
def cites(s):
    out=[]
    for m in re.finditer(r'\b([NP])(\d{1,4})(?:-[NP]?(\d{1,4}))?\b',s):
        a=int(m.group(2)); b=int(m.group(3)) if m.group(3) else a
        for k in range(a,b+1 if b>=a else a+1): out.append(m.group(1)+str(k))
    return out
def inrev(n,c):
    v=n.strip('$%').replace(',','')
    for k in c:
        t=rv.get(k,'').replace(',','').replace(' ','')
        if v in t: return True
    return False
print('=== A. numbers not found in the cited review')
for f in files:
    for i,l in enumerate(io.open(f,encoding='utf-8').read().split('\n'),1):
        c=cites(l)
        if not c: continue
        bad=[n for n in nums(l) if not inrev(n,c) and len(n.strip('$%'))>0]
        if bad: print(f[:2],i,bad,c[:4],l[:170])
print('=== B. numbers without any source word (table rows skipped)')
for f in files:
    for i,l in enumerate(io.open(f,encoding='utf-8').read().split('\n'),1):
        if l.startswith('|') or l.startswith('#'): continue
        if nums(l) and not TOK.search(l): print(f[:2],i,l[:200])
