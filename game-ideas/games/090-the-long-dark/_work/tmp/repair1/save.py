import json,glob,re,os,time
G='/home/claude/run/game-ideas/games/090-the-long-dark/_work/pages/'
names={'16740202':'steamdb-2-36','4737':'dev-diary-oct-2024-cougar','599638172337498058':'steam-cougar-still-there','18590607':'steamdb-2-42','17697183':'steamdb-2-40','13221996':'steamdb-2-27','16548171':'steamdb-2-33','11507796':'steamdb-2-17','18774559':'steamdb-2-44','14750005':'steamdb-2-28','12243327':'steamdb-2-23','10143117':'steamdb-part-one-dec-2022','10888573':'steamdb-part-two','14925473':'steamdb-2-31','15191629':'steamdb-2-32','18388623':'steamdb-other-game','11583302':'steamdb-2-19'}
fs=[f for f in glob.glob('/root/.claude/projects/-home-user/**/*.jsonl',recursive=True) if os.path.getmtime(f)>time.time()-7200]
use={}; done=set()
for f in fs:
    for l in open(f):
        if 'WebFetch' not in l and 'tool_result' not in l: continue
        try: d=json.loads(l)
        except: continue
        c=(d.get('message') or {}).get('content')
        if not isinstance(c,list): continue
        for x in c:
            if x.get('type')=='tool_use' and x.get('name')=='WebFetch': use[x['id']]=x['input']['url']
            if x.get('type')=='tool_result' and x.get('tool_use_id') in use:
                u=use[x['tool_use_id']]; t=x['content']; t=t if isinstance(t,str) else '\n'.join(y.get('text','') for y in t)
                k=re.search(r'(\d+)$',u)
                if k and k[1] in names and k[1] not in done and 'Not fetched' not in t[:40]:
                    done.add(k[1]); n='The page is about another game (Bellwright); nothing of it was used.\n' if k[1]=='18388623' else ''
                    open(G+'repair1-'+names[k[1]]+'.txt','w').write(f'ADDRESS: {u}\nREAD ON: 2026-12-29 (as given back by WebFetch, not the raw page)\n{n}{t}\n')
print(len(done), set(names)-done, len(fs))
