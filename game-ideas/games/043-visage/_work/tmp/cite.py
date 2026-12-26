import json,re,sys
base='D:/Omar Games/games/043-visage/'
rows={r['n']:r for r in map(json.loads,open(base+'_work/reviews/raw.jsonl',encoding='utf8')) if r['n']}
fn=sys.argv[1]; W=int(sys.argv[2]) if len(sys.argv)>2 else 330
skip=set(sys.argv[3].split(',')) if len(sys.argv)>3 else set()
txt=open(base+fn,encoding='utf8').read()
stop=set('this that with from they them there their which have been when what were will would could about because after before every only more than then some most into over also here where while each other still even just like very your you the and for not but are was has had his her its all any can one two out off who how why too players player game says reviews review translated first second third chapter'.split())
seen=set()
for line in txt.split('\n'):
    for sent in re.split(r'(?<=[.;])\s+|\|',line):
        cites=re.findall(r'\b([NP]\d{1,3})\b',sent)
        for c in cites:
            if c in skip or (c,sent) in seen or c not in rows or c in('N12','P12'): continue
            seen.add((c,sent))
            t=re.sub(r'\s+',' ',rows[c]['text']); toks={w for w in re.findall(r"[a-z']{4,}",sent.lower()) if w not in stop}|set(re.findall(r'\d+',re.sub(r'[NP]\d+','',sent)))
            best=(-1,0)
            low=t.lower()
            for i in range(0,max(1,len(t)-W+60),50):
                s=sum(1 for w in toks if w in low[i:i+W])
                if s>best[0]: best=(s,i)
            print(f"[{c} {rows[c]['language'][:4]} {rows[c]['date'][:7]} {rows[c]['hours_then']}h] CLAIM: {sent.strip()[:230]}\n    -> ({best[0]}) {t[best[1]:best[1]+W]}")
