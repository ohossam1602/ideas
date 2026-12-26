import json,re,sys
L=[json.loads(x) for x in open(sys.argv[1],encoding='utf-8') if x.strip()]
print({r['kind'] for r in L})
pat=re.compile(r"too short|very short|so short|quite short|pretty short|short (game|story|campaign|experience|lived)|game is short|is short|short,|short\.|length|коротк|太短|短い|kurz\b|trop court|muy corto|muito curto|za krótk|çok kısa",re.I)
neg=[r for r in L if str(r['kind']).lower().startswith('n')]
print(len(neg))
m=[]
for r in neg:
    x=pat.search(r['text'])
    if x: m.append((r['date'],r['n'],r['text'][max(0,x.start()-110):x.end()+70].replace('\n',' ')))
print(len(m))
for d,n,s in sorted(m): print(d,n,s)
