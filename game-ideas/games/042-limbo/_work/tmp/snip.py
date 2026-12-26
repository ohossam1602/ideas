import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
L=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
T=[r for r in L if r['text'].strip()]
w=int(sys.argv[2]); flags=re.I
rx=re.compile(sys.argv[1],flags)
out=[]
for r in T:
    t=' '.join(r['text'].split())
    m=rx.search(t)
    if m:
        a=max(0,m.start()-w); b=min(len(t),m.end()+w)
        out.append(f"{r['n']}:{t[a:b]}")
print(len(out))
print('\n'.join(out))
