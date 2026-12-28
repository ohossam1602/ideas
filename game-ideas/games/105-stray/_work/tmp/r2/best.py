import json,re
R={r['n']:r for r in json.load(open('all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(f): n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
def b(k,code,rx,m=7,mx=210):
    print(f'## {k} {code}')
    o=[]
    for n in C:
        if n[0]!=k or not C[n]&set(code.split()) or R[n]['language']!='english' or not n[1].isdigit(): continue
        t=re.sub(r'\s+',' ',R[n]['text'])
        for s in re.split(r'(?<=[.!?])\s+',t):
            if re.search(rx,s,re.I) and 25<len(s)<mx: o.append((R[n]['helpful'],n,s)); break
    for h,n,s in sorted(o,reverse=True)[:m]: print(h,n,f"{(R[n]['hours_then'] or 0):.0f}h",s)
b('P','+g','look|visual|graphic|beaut|neon|light'); b('P','+s','story|plot|narrat'); b('P','+c','cat'); b('P','+y','cry|cried|tear|heart|emotion|sad'); b('P','+a','atmos|mood|vibe|immers')
b('P','+w +r','robot|world|companion'); b('P','+u','music|sound|track|score'); b('P','+V','detail|love|care'); b('P','+k','scratch|knock|sleep|nap|push'); b('P','+x','explor|corner|wander|roof'); b('P','+q','relax|calm|cozy|peace|chill')
b('P','+i','unique|idea|concept|fresh|perspective'); b('P','+m','meow'); b('P','+z','puzzle'); b('P','+b','B-?12|drone'); b('P','+p','worth|price|\$|money'); b('P','+t','control|easy|simple'); b('P','+o','deck|run|perform|optimi|smooth')
b('P','+l','short|length|hour|long|stay'); b('P','+d','achiev|100|collect|again|repl'); b('P','+v','pace|pacing|variety|mix|balance'); b('P','+L','my (own )?cat|cat'); b('P','+e','ending|end'); b('P','+h +f','chase|stealth|zurk|tense'); b('P','+n','daughter|son|wife|kid|child|girlfriend|beginner|gamer|family'); b('P','wm','wish|sequel|more')
