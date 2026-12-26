import json,re,sys,random
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/047-somerville/_work/reviews/raw.jsonl',encoding='utf-8')]
def norm(s):
    return re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"').lower()).strip()
qs=[]
for f in ['08-what-players-liked.md','09-what-players-disliked.md']:
    for line in open('D:/Omar Games/games/047-somerville/'+f,encoding='utf-8'):
        if line.startswith('- **Players:**'):
            for q in re.findall(r'"([^"]{12,}(?:"[^"]*"[^"]*)*?)"',line):
                qs.append((f[:2],q))
print(len(qs),'player quotes')
random.seed(2026)
for f,q in random.sample(qs,8):
    key=norm(q).rstrip('.!?,')[:45]
    hits=[r for r in R if key in norm(r.get('text') or '')]
    print('\n=== file',f,'|',q)
    for r in hits[:2]:
        t=r['text']; i=norm(t).find(key)
        print('   ',r['n'],r['kind'],r['date'],r['language'],'helpful',r.get('helpful'),'len',len(t))
        print('   CTX:',norm(t)[max(0,i-350):i+len(key)+300])
    if not hits: print('    NOT FOUND in raw text (translation?)')
