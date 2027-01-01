exec(open('judge.py').read())
def hits(t): return [int(l.split()[0]) for l in open('h-%s.txt'%t,encoding='utf-8') if l.strip()]
for t in NO:
    h=hits(t); print(t,'hits',len(h),'no',len(NO[t]&set(h)),'yes',len(set(h)-NO[t]), 'stray',sorted(NO[t]-set(h)))
