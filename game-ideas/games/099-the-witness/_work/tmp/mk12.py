import re,json
src=open('/home/claude/gmwork/games/099-the-witness/_work/tmp/themes.py').read()
ns={}
seg=src[src.index('N={'):src.index("random.seed")]
exec(seg,ns);N=ns['N']
R=[json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')]
name={'repeat':'Repetition','story':'Story','pretent':'Pretentious','rules':'Rules, hints','sick':'Sickness','slow':'Slow','ending':'Ending','redo':'Redo the one before','colour':'Colour-blind','sound':'Sound','flash':'Flashing','price':'Price','music':'Music','challenge':'Challenge','map':'Map, lost','bug':'Bugs','env':'Landscape lines','mobile':'Phone game','guide':'Guide used','rude':'The maker','talos':'Talos'}
out=[]
for k,p in N.items():
    if k in('talos',): continue
    c={'negative':0,'positive':0}
    for d in R:
        if re.search(p,d['text'],re.I): c[d['kind']]+=1
    q=p.replace('|',' / ')
    out.append(f"| {name[k]} | {c['negative']} | {c['positive']} | `{q}` |")
g=open('/home/claude/gmwork/games/099-the-witness/_work/tmp/games.py').read()
s=g[g.index('G={'):g.index('\nfor g,p')]
exec(s,ns);G=ns['G']
o2=[]
for k in ['The Talos Principle','Braid','Myst / Riven','Portal','Sudoku','The Looker','Outer Wilds','Antichamber','Dark Souls','The Room','Fez','Turing Test','Quern','Obra Dinn','Superliminal','Baba Is You','Blue Prince','Order of the Sinking Star','Monument Valley','Manifold Garden','Firewatch','Lingo','Taiji','Tunic','Stanley Parable','Lorelei','Viewfinder']:
    p=G[k];c={'negative':0,'positive':0}
    for d in R:
        if re.search(p,d['text'],re.I): c[d['kind']]+=1
    o2.append(f"| {k} | {c['negative']} | {c['positive']} | `{p.replace('|',' / ')}` |")
open('/home/claude/gmwork/games/099-the-witness/_work/tmp/t1.md','w').write('\n'.join(out))
open('/home/claude/gmwork/games/099-the-witness/_work/tmp/t2.md','w').write('\n'.join(o2))
