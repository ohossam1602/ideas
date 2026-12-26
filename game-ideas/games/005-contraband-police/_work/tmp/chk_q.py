import re,glob,json
src=[]
for f in glob.glob('_work/pages/*.txt')+glob.glob('_work/steam/*'):
    try: src.append(open(f,encoding='utf-8',errors='ignore').read())
    except: pass
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    src.append(json.loads(l)['text'])
def norm(s):
    s=s.lower().replace('\u2019',"'").replace('\u201c','"').replace('\u201d','"')
    return re.sub(r'\s+',' ',s)
blob=norm(' \n '.join(src))
out=[]
for f in sorted(glob.glob('[0-9][0-9]-*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"\n]{2,400})"|\u201c([^\u201d\n]{2,400})\u201d',line):
            q=m.group(1) or m.group(2)
            parts=[p.strip(' .,;:!?') for p in re.split(r'\.\.\.|\u2026',norm(q)) if p.strip()]
            if not all(p in blob for p in parts if p):
                tail=line[m.end():m.end()+40].strip()
                out.append((f,i,q,tail))
for o in out: print(o[0][:2],o[1],'|',o[2][:110],'|',o[3][:40])
print(len(out))
