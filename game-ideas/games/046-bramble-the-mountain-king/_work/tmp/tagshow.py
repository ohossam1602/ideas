# usage: tagshow.py neg|pos MAXCHARS TAG[,TAG2] [skip] : prints short reviews carrying a tag, first MAXCHARS characters
import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
b='D:/Omar Games/games/046-bramble-the-mountain-king/_work/'
rows={}
for l in open(b+'reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rows[d['n']]=d
kind,mx,tags=sys.argv[1],int(sys.argv[2]),sys.argv[3].split(',')
for l in open(b+('tags-neg.txt' if kind=='neg' else 'tags-pos.txt'),encoding='utf-8'):
    p=l.split()
    if len(p)<2: continue
    if any(t in p[1:] for t in tags):
        t=re.sub(r'\s+',' ',rows[p[0]].get('text') or '')
        if len(t)<=mx: print(f"[{p[0]}] {t}")
