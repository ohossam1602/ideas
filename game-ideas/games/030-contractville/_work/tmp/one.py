import json,re,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
# one.py raw.jsonl kind regex width show(0/1)
f,kind,rx,w,show=sys.argv[1],sys.argv[2],re.compile(sys.argv[3],re.I),int(sys.argv[4]),int(sys.argv[5])
rows=[json.loads(l) for l in open(f,encoding='utf-8') if l.strip()]
rows=[r for r in rows if re.match(r'[NP]\d+$',r.get('n','')) and (kind=='all' or r['kind']==kind)]
hits=[];words=collections.Counter()
for r in rows:
    m=rx.search(r['text'])
    if m:
        hits.append(r); words[m.group(0).lower()]+=1
        if show:
            t=r['text'].replace('\n',' '); a=max(0,m.start()-w); b=min(len(t),m.end()+w)
            print(r['n'],'|',t[a:b])
print('HITS',len(hits),'of',len(rows)); print(words.most_common(60))
