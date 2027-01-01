import json,re,sys
B='/home/claude/gmwork/games/043-visage/_work/'
rs=[json.loads(l) for l in open(B+'reviews/raw.jsonl',encoding='utf-8')]
rs=[r for r in rs if re.fullmatch(r'[NP]\d+',r.get('n') or '')]
g={}
exec(open(B+'how-often/words.py',encoding='utf-8').read(),g); T=g['T']
def cjk(t): return len(re.findall(r'[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]',t))>len(t)*.2
def hits(topic,k,a,b):
    side,pats=T[topic]; P=re.compile('|'.join('(?:%s)'%p for p in pats),re.I); out=[]
    for r in rs:
        if r['n'][0]!=side: continue
        t=r['text']
        if r['language']=='german': t=re.sub(r'\bdie\b','_',t,flags=re.I)
        c=cjk(t); x,y=(a//3,b//3) if c else (a,b)
        e=-1;o=[]
        for m in P.finditer(t):
            if m.start()<e: continue
            o.append(re.sub(r'\s+',' ',t[max(0,m.start()-x):m.end()+y]).strip()); e=m.end()+y
            if len(o)==k: break
        if o: out.append((r['n'][1:],' || '.join(o)))
    return out
if __name__=='__main__':
    print({t:len(hits(t,1,1,1)) for t in T})
    allh=set(n for t in T if T[t][0]=='N' for n,_ in hits(t,1,1,1)); print('neg with no hit in any list',995-len(allh))
    for r in rs:
        if r['n'][0]=='N' and re.search(r'\bVR\b|virtual.?reality|виртуальн|虚拟现实',r['text'],re.I): print('VR',r['n'],r['date'],[r['text'][max(0,m.start()-50):m.end()+50].replace('\n',' ') for m in re.finditer(r'\bVR\b|virtual.?reality',r['text'],re.I)][:2])
