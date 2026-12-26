import sys,json
raw={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); raw[d['n']]=d
def show(k,n,find=None):
    d=raw.get(k)
    if not d: print(k,'MISSING'); return
    t=d['text'].replace('\n',' ')
    head=f"[{k} {d['date']} {d['hours_total']}h {d['language']} helpful {d['helpful']} len {len(t)}]"
    if find:
        import re
        hits=[m.start() for m in re.finditer(find,t,re.I)]
        if not hits: print(head,'NO HIT for',find, '::', t[:n]); return
        print(head, ' ... '.join(t[max(0,h-n//2):h+n//2] for h in hits[:3]))
    else:
        print(head,t[:n])
if __name__=='__main__':
    n=int(sys.argv[1])
    for a in sys.argv[2:]:
        if ':' in a:
            k,f=a.split(':',1); show(k,n,f)
        else: show(a,n)
