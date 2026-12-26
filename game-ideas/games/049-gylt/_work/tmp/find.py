import sys,json,re
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
idx={str(r['n']):r for r in rows}
def show(k,pat,w=300):
    r=idx[k]; t=re.sub(r'\s+',' ',r['text'])
    hits=[m.start() for m in re.finditer(pat,t,re.I)]
    if not hits:
        print(f"{k} [{r['language']}] (NO HIT for {pat}) {t[:250]}"); return
    for h in hits[:2]:
        print(f"{k} [{r['language']}] ...{t[max(0,h-w//2):h+w//2]}...")
for spec in sys.argv[2:]:
    k,pat=spec.split('=',1)
    show(k,pat)
