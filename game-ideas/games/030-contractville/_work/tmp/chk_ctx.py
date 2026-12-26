exec(open('chk_quotes.py',encoding='utf-8').read().split("random.seed(5)")[0])
seen=set()
for f,q,after in quotes:
    key=norm(q.split('[...]')[0]).strip(' .,!?')[:60]
    hit=[(r,s) for r,s in N if key in s]
    if not hit or key in seen: continue
    seen.add(key)
    r,s=hit[0]; i=s.find(key)
    ctx=s[max(0,i-130):i+len(key)+110]
    print('%s|%s %s %s %sh|%s'%(f[:2],r['n'],r['date'][:7],r['kind'][:3],r['hours_then'],ctx))
