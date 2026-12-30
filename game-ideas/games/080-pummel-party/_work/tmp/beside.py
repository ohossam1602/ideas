# for every cited review: the sentences that cite it (files 00-10), then its whole text; in portions
import json,re,os,glob
G='/home/claude/gmwork/games/080-pummel-party/'
L={r['n']:r for r in map(json.loads,open(G+'_work/reviews/raw.jsonl'))}
C={}
for p in sorted(glob.glob(G+'0[0-9]*.md')+glob.glob(G+'10*.md')):
    f=os.path.basename(p)[:2]
    for i,l in enumerate(open(p),1):
        l=l.strip()
        parts=re.split(r'(?<=[.;:!?)])\s+|(?=\s\|)',l) if len(l)>160 else [l]
        # keep head of table row
        head=l.split('|')[1].strip()[:30]+' ~ ' if l.startswith('|') and len(l)>160 else ''
        for j,s in enumerate(parts):
            for n in set(re.findall(r'\b([NP]\d{1,3})\b',s)):
                prev=parts[j-1][-90:]+' ' if j and len(s)<90 else ''
                C.setdefault(n,[]).append(f'{f}:{i} {head}{prev}{s.strip()[:330]}')
out=[];cur='';k=0
def fl():
    global cur,k
    if cur:
        k+=1;open(G+f'_work/tmp/beside-{k:02d}.txt','w').write(cur);cur=''
for n in sorted(C,key=lambda x:(x[0],int(x[1:]))):
    r=L[n]
    s=f'### {n} {r["date"][:10]} {r["hours_then"]}h\n'+'\n'.join('  <'+c for c in C[n])+'\n'+re.sub(r'\s*\n\s*',' / ',r['text']).strip()+'\n\n'
    if len(cur.encode())+len(s.encode())>62000: fl()
    cur+=s
fl()
print(len(C),k)
