import sys,re,glob,os,json,collections
d=r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work'
seen={}
def order(f):
    return f
for f in sorted(glob.glob(os.path.join(d,'pages','metacritic-com-game-animal*user-reviews*.txt'))):
    t=open(f,encoding='utf-8',errors='replace').read().split('\n')
    t=[x for x in t if x.strip()]
    i=0
    base=os.path.basename(f)
    while i<len(t)-3:
        if re.match(r'^[A-Z][a-z]{2} \d{1,2}, 20\d\d$',t[i]) and re.match(r'^\d{1,2}$',t[i+1]):
            j=i+3;body=[]
            while j<len(t) and not t[j].endswith('Report'):
                body.append(t[j]);j+=1
            plat=t[j] if j<len(t) else ''
            what='hhp' if 'happy-home' in f else ('ns2' if 'Switch 2' in plat else 'game')
            key=(t[i],t[i+2],'hhp' if 'happy-home' in f else 'game')
            if key not in seen:
                seen[key]=dict(date=t[i],score=int(t[i+1]),text=' '.join(body).strip(),what=what)
            i=j
        i+=1
rows=list(seen.values())
import time
def dk(r): return time.strptime(r['date'],'%b %d, %Y')
rows.sort(key=dk)
P=N=0
out=[]
for r in rows:
    if r['score']>=8: P+=1; r['n']=f'P{P}'
    else: N+=1; r['n']=f'N{N}'
    out.append(r)
with open(os.path.join(d,'reviews','raw.jsonl'),'w',encoding='utf-8') as g:
    for r in out:
        g.write(json.dumps({'n':r['n'],'score':r['score'],'date':time.strftime('%Y-%m-%d',dk(r)),'what':r['what'],'text':r['text']},ensure_ascii=False)+'\n')
print(len(out),'reviews; P',P,'N',N, collections.Counter(r['what'] for r in out))
print('score', sorted(collections.Counter((r['what'],r['score']) for r in out).items()))
print('hidden', sum('SPOILER ALERT' in r['text'] for r in out), 'empty', sum(len(r['text'])<3 for r in out), 'chars', sum(len(r['text']) for r in out))
print('years', sorted(collections.Counter(r['date'][-4:] for r in out).items()))
