import json,sys,re
R={}
for l in open('D:/Omar Games/games/025-espresso-tycoon/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R[r.get('n')]=r
mode=sys.argv[1]
if mode=='show':
    mx=int(sys.argv[2])
    for n in sys.argv[3:]:
        r=R[n]
        print('==',n,r.get('language'),{k:v for k,v in r.items() if k not in('text','developer_answer','n','language')})
        print(r['text'][:mx])
        if r.get('developer_answer'): print('  DEV:',r['developer_answer'][:mx])
elif mode=='find':
    pat=re.compile(sys.argv[2],re.I); lim=int(sys.argv[3]) if len(sys.argv)>3 else 40; w=int(sys.argv[4]) if len(sys.argv)>4 else 120
    who=sys.argv[5] if len(sys.argv)>5 else 'text'
    c=0
    for n,r in R.items():
        t=(r.get(who) or '')
        ms=list(pat.finditer(t))
        if ms:
            c+=1
            if c<=lim:
                m=ms[0]; s=t[max(0,m.start()-w):m.end()+w].replace('\n',' ')
                print(n,r.get('language'),'|',s)
    print('hits',c)
elif mode=='count':
    pat=re.compile(sys.argv[2],re.I)
    p=[n for n,r in R.items() if n and n[0]=='P' and pat.search(r.get('text') or '')]
    q=[n for n,r in R.items() if n and n[0]=='N' and pat.search(r.get('text') or '')]
    print('positive',len(p),'negative',len(q)); print(' '.join(p[:80])); print(' '.join(q[:80]))
