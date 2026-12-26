import sys,re,json,glob,os
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/029-zoo-simulator/'
def norm(s):
    s=s.lower().replace('’',"'").replace('“','"').replace('”','"').replace('´',"'")
    return re.sub(r'[^a-z0-9äöüßéèçà]+',' ',s).strip()
R=[]
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R.append((r['n'],r['kind'],r['language'],r['free'],norm(r.get('text') or r.get('review') or '')))
P=[]
for f in glob.glob(base+'_work/pages/*')+glob.glob(base+'_work/steam/*.md'):
    try: P.append((os.path.basename(f),norm(open(f,encoding='utf-8',errors='replace').read())))
    except Exception as e: pass
for f in sys.argv[1:]:
    t=open(base+f,encoding='utf-8').read()
    print('#####',f)
    for m in re.finditer(r'"([^"\n]{18,400})"([^"\n]{0,45})',t):
        q=m.group(1); parts=[norm(x) for x in re.split(r'\(\.\.\.\)|\.\.\.',q)]
        parts=[p for p in parts if len(p)>8]
        hit=[(n,k,la,'FREE' if fr else 'bought') for n,k,la,fr,tx in R if parts and all(p in tx for p in parts)]
        ph=[n for n,tx in P if parts and all(p in tx for p in parts)] if not hit else []
        print(('OK ' if hit else ('page ' if ph else 'NOT FOUND ')), hit[:3] or [x[:60] for x in ph[:2]], '|', q[:110],'|',m.group(2)[:40])
