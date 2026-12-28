import json,sys,os,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf8')]
def clean(t): return re.sub(r'\s+',' ',t).strip()
def est(t):
    c=0
    for ch in t:
        o=ord(ch)
        c+= 1.1 if o>0x2e80 else (0.45 if o>0x370 else 0.25)
    return c
tot={'N':0,'P':0}
out={'N':[],'P':[]}
for r in rows:
    k=r['n'][0]; t=clean(r['text'])
    L='[%s|%s|%sh|%s%s%s] %s'%(r['n'],r['date'][:7],r['hours_then'],r['language'][:4],'|refund' if r['refunded'] else '','|h%d'%r['helpful'] if r['helpful'] else '',t)
    tot[k]+=est(L); out[k].append((r['n'],L,est(L)))
print(tot)
for k in 'NP':
    f=0;cur=[];s=0
    start=1
    for n,L,e in out[k]:
        if k=='N' and int(n[1:])<=93: 
            # remainder only
            continue
        if s+e>22000 and cur:
            f+=1; open('tmp/full-%s%02d.txt'%(k,f),'w',encoding='utf8').write('\n'.join(cur)); cur=[];s=0
        cur.append(L); s+=e
    f+=1; open('tmp/full-%s%02d.txt'%(k,f),'w',encoding='utf8').write('\n'.join(cur))
    print(k,f)
# remainders of N1..N93
port=open('reviews/negative-01.txt',encoding='utf8').read()
rest=[]
for m in re.finditer(r'\[(N\d+) \|[^\n]*?\[\+(\d+) characters\]',port):
    n=m.group(1); c=int(m.group(2))
    r=[x for x in rows if x['n']==n][0]; t=clean(r['text'])
    rest.append('[%s rest] ...%s'%(n,t[-(c+20):]))
open('tmp/rest-N01.txt','w',encoding='utf8').write('\n'.join(rest))
