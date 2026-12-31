import json,re
B='/home/claude/gmwork/games/073-peak/_work/'
R=[json.loads(l) for l in open(B+'reviews/raw.jsonl')]; R=[r for r in R if r.get('text')]
def clean(p):
    p=re.sub(r'\[([^\]^])[^\]]*\]',r'\1',p); p=re.sub(r'\(\?!.*?\)','',p)
    p=re.sub(r'\.\{0,\d+\}',' … ',p); p=re.sub(r'\[\^.*?\]\{0,\d+\}',' … ',p)
    p=p.replace('\\b','').replace('\\s?','').replace('\\d+(\\.\\d+)?','(number)').replace('\\','')
    p=p.replace('.?',"'").replace('?','').replace('+','')
    pass
    p=re.sub(r'\s+',' ',p.replace('|',', ')).replace(' ,',',').replace('( ','(').replace(' )',')')
    return p.strip()
out=[]
for l in open(B+'word-lists-repair.tsv'):
    a,b=l.rstrip('\n').split('\t'); rx=re.compile(b,re.I)
    # same whitespace cleaning as when the hits were read
    h=[r['n'] for r in R if rx.search(re.sub(r'(.)\1{5,}',r'\1\1\1',re.sub(r'\s+',' ',r['text'])))]
    n=sum(x[0]=='N' for x in h); out.append(f"| {a} | {n} | {len(h)-n} | {clean(b)} |"); print(a,n,len(h)-n)
open(B+'tmp/wl2.md','w').write('\n'.join(out)+'\n')
