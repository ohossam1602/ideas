import re,glob,json,os
base='D:/Omar Games/games/019-aquarist/'
src=[]
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); src.append(r['text']); src.append(r.get('developer_answer') or '')
for f in glob.glob(base+'_work/pages/*.txt')+glob.glob(base+'_work/steam/*.md')+[base+'_work/steam/community.json']:
    src.append(open(f,encoding='utf-8',errors='replace').read())
def norm(s):
    s=s.lower().replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
    return re.sub(r'\s+',' ',s)
big=norm(' \n '.join(src))
for f in sorted(glob.glob(base+'[0-9][0-9]-*.md')):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"]{1,60})"',l):
            q=m.group(1).strip()
            if len(q.split())>3 or not q: continue
            k=norm(q).strip(' .,!?:;…')
            if k and k not in big:
                print(f"{os.path.basename(f)[:2]}:{i}: \"{q}\"  | …{l[max(0,m.start()-70):m.end()+30].strip()}")
