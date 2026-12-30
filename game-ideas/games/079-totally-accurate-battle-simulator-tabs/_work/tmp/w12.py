import json,re
L=json.load(open('_work/tmp/lists.json'))
R=[json.loads(l) for l in open('_work/reviews/raw.jsonl')]
def side(r): return 'N' if (str(r['n']).startswith('N') or 'neg' in str(r['kind'])) else 'P'
def cnt(rx):
    c=re.compile(rx,re.I); h=[side(r) for r in R if c.search(r['text'])]
    return h.count('N'),h.count('P')
want=[]
for f,k in (('topics.txt','L01 L02 L03 L04 L05 L06 L07 L10 L13 L15 D01 D02 D05'),('topics3.txt','L09 L09b L12 L11 L11b L14b L18 L19')):
    for l in open('_work/tmp/'+f):
        if l.strip() and l.split()[0] in k.split(): want.append(l.rstrip('\n'))
pt={'L01':'08-1 funny','L02':'08-5 physics','L03':'08-7 many units','L04':'08-4 freedom, sandbox','L05':'08-2 making own things','L06':'08-12 taking over a unit','L07':'08-10 secrets','L10':'08-6 thinking','L13':'08-3 makers, updates','L15':'08-17 slow motion','D01':'09-1 boring soon','D02':'09-2 slow computer','D05':'09-5 names workshop or mods','L09':'08-9 childhood','L09b':'08-9 videos','L12':'08-13 and 06 sound and music','L11':'08-8 and 04 look','L11b':'08-8 maps','L14b':'08-15 and 03 sale','L18':'08-16 rest','L19':'08-11 chance'}
W=''
for l in want:
    name,s,rx=l.split('|',2); n,p=cnt(rx)
    W+=f"{pt[name.split()[0]]} [{s}]: N {n}, P {p}\n    {rx}\n"
H=''.join(f"| {k} | {len(v)} | {', '.join(map(str,v))} |\n" for k,v in L.items())
t=open('_work/tmp/12.tpl').read().replace('@@HAND@@',H).replace('@@WORDS@@',W)
open('12-sources.md','w').write(t)
