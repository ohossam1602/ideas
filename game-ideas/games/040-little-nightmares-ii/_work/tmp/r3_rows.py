import sys
rows=[l.rstrip('\n') for l in open('_work/tmp/r3_rows.txt',encoding='utf-8') if l.strip()]
txt={}
for r in rows:
    p=r.split(' | ')
    ok=len(p)==4 and r.count('|')==3
    f,o,n,s=(p+['']*4)[:4]
    t=txt.setdefault(f,open(f,encoding='utf-8').read())
    c=t.count(o)
    print(f,'parts ok' if ok else 'BAD PARTS','count',c,'|',o[:60])
    if c==1: txt[f]=t.replace(o,n)
for r in rows:
    f,o,n,s=r.split(' | '); print('after',txt[f].count(n))
