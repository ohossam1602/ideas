import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def f(label,rx,year=None,lang=None,limit=6,ctx=80):
    n=0
    for d in R:
        if year and not d['date'].startswith(str(year)): continue
        if lang and d['language']!=lang: continue
        m=re.search(rx,d.get('text',''),re.I|re.S)
        if m:
            s=max(0,m.start()-ctx); e=min(len(d['text']),m.end()+ctx)
            print(label,'|',d['n'],d['date'],d['language'],d['hours_total'],'|',d['text'][s:e].replace('\n',' '))
            n+=1
            if n>=limit: break
    if not n: print(label,'NONE')
f('grats','congratulat',2020)
f('ml_limit',r'\b(4|2) ?ml\b',2019)
f('coldwater',r'cold water',2020)
f('newdish','everything gets harder',2024)
f('noplot','no actual plot')
f('narrative','compelling storyline')
f('suggest','suggest what is happening')
f('tap','SHHH')
f('volume','Volume levels are very high')
f('unbearable','unbearably loud')
print('----')
f('newdish2','It is not fun\.',2024)
f('mozz','mozzarella.{0,60}(ml|oil)|(ml|oil).{0,60}mozzarella',None)
f('mozz2',r'mozzarell|モッツァレラ|马苏里拉',2019)
f('cool','(cold|cool).{0,40}(water|tap)',2020,None,4)
f('cool2',r'冷水|水龙头|冷や|冷まし',2020,None,4)
