import json,re
r=[json.loads(l) for l in open('../reviews/raw.jsonl')]
def w(s): return sum(.27 if ord(c)<128 else .45 if ord(c)<0x600 else .95 for c in s)
tot=0
for k,p in(('negative','N'),('positive','P')):
  n=1;buf=[];t=0
  def save():
    global tot
    open(f'full-{p}{n:02d}.txt','w').write('\n'.join(buf)); 
  for x in r:
    if x['kind']!=k: continue
    s=re.sub(r'\s+',' ',x['text']); s=re.sub(r'(.)\1{5,}',r'\1\1\1',s); s=re.sub(r'(.{2,30}?)\1{5,}',r'\1\1[rep]',s)
    l=f"[{x['n']} {x['date'][2:7]} {x['hours_then']}h {x['language'][:3]}{' REF' if x['refunded'] else ''}{' h'+str(x['helpful']) if x['helpful']>=50 else ''}] {s}"
    a=w(l)
    if t+a>21500: save(); tot+=t; n+=1;buf=[];t=0
    buf.append(l);t+=a
  save(); tot+=t; print(k,n)
print(int(tot), set(x['developer_answer'] for x in r))
