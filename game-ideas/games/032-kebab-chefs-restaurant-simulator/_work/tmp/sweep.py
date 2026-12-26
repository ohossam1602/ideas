import re, json, sys
rows={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    if l.strip():
        r=json.loads(l); rows[r['n']]=r
notes=open('_work/notes.md',encoding='utf-8').read().split('\n')
def note_for(k):
    pat=re.compile(r'(?<![A-Za-z0-9])'+k+r'(?![0-9])')
    hits=[n.strip() for n in notes if pat.search(n)]
    hits.sort(key=lambda n: (0 if re.match(r'-?\s*\**'+k+r'\b',n) else 1, -len(n)))
    return hits[:2]
def outside_quotes(line, pos):
    return line[:pos].count('"')%2==0
files=sys.argv[1].split(',')
printed=set()
tot=0; nonote=0
for f in files:
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        ks=[m.group(1) for m in re.finditer(r'(?<![A-Za-z0-9])([NP]\d{1,4})(?![0-9])', line) if m.group(1) in rows and outside_quotes(line,m.start())]
        if not ks: continue
        ks=list(dict.fromkeys(ks))
        ms=[m for m in re.finditer(r'(?<![A-Za-z0-9])([NP]\d{1,4})(?![0-9])', line) if m.group(1) in rows and outside_quotes(line,m.start())]
        groups=[]
        for m in ms:
            if groups and m.start()-groups[-1][-1].end()<=3: groups[-1].append(m)
            else: groups.append([m])
        for g in groups:
            st=g[0].start(); en=g[-1].end()
            print('L%d [%s] ...%s' % (i, ','.join(x.group(1) for x in g), line[max(0,st-int(sys.argv[2])):st].strip()))
        for k in ks:
            tot+=1
            if k in printed: continue
            printed.add(k)
            h=note_for(k)
            if not h: nonote+=1; print('   %s: (no note)' % k)
            else: print('   %s: %s' % (k, ' // '.join(x[:int(sys.argv[3])] for x in h)))
print('citations',tot,'distinct',len(printed),'without note',nonote,file=sys.stderr)
