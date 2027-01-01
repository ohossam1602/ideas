# count.py TOPIC [all N12 P34 ...]: for each review the place where the strongest word of a list stands (one line each), into _work/tmp/h-TOPIC.txt
import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
B='/home/claude/gmwork/games/043-visage/_work/'
rs=[json.loads(l) for l in open(B+'reviews/raw.jsonl',encoding='utf-8')]
rs=[r for r in rs if re.fullmatch(r'[NP]\d+',r.get('n') or '')]
exec(open(B+'how-often/words.py',encoding='utf-8').read())
def cjk(t): return len(re.findall(r'[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]',t))>len(t)*.2
W=None
def win(t,m,a=45,b=55):
    if W: a,b=W
    if cjk(t): a,b=min(a,14),min(b,18)
    s=t[max(0,m.start()-a):m.end()+b]
    return re.sub(r'\s+',' ',s).strip()
def run(topic):
    side,pats=T[topic]; out=[]
    P=[re.compile(p,re.I) for p in pats]
    for r in rs:
        if r['n'][0]!=side: continue
        if r['language']=='german': r=dict(r,text=re.sub(r'\bdie\b','_',r['text'],flags=re.I))
        for p in P:
            m=p.search(r['text'])
            if m: out.append(r['n'][1:]+' '+win(r['text'],m)); break
    return out
if __name__=='__main__':
    if sys.argv[1]=='-s': W=(28,34); del sys.argv[1]
    if len(sys.argv)>2 and sys.argv[2]=='all':
        side,pats=T[sys.argv[1]]; P=re.compile('|'.join('(?:%s)'%p for p in pats),re.I)
        for r in rs:
            if r['n'] in sys.argv[3:]:
                e=-1;o=[]
                for m in P.finditer(r['text']):
                    if m.start()<e: continue
                    o.append(win(r["text"],m,60,70)); e=m.end()+70
                print(r['n'],' || '.join(o[:5]))
    else:
        for t in (sys.argv[1:] or T):
            o=run(t); s='\n'.join(o); open(B+'tmp/h-%s.txt'%t,'w',encoding='utf-8').write(s+'\n'); print(t,len(o),len(s))
