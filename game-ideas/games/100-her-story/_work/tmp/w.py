import json,re,sys
r=[json.loads(l) for l in open('/home/claude/gmwork/games/100-her-story/_work/reviews/raw.jsonl')]
if sys.argv[1]=='-f':
    pat=re.compile(sys.argv[2],re.I); n=int(sys.argv[3]) if len(sys.argv)>3 else 100; w=int(sys.argv[4]) if len(sys.argv)>4 else 130
    hits=[(x,m) for x in r for m in [pat.search(x['text'])] if m]
    print('HITS',len(hits),'neg',sum(1 for x,m in hits if x['n'][0]=='N'))
    for x,m in hits[:n]:
        print(x['n'],'|',x['text'][max(0,m.start()-w):m.end()+w].replace('\n',' '))
else:
    d={x['n']:x for x in r}
    for k in sys.argv[1:]:
        print('##',k,d[k]['date'],d[k]['language'],'\n',d[k]['text'].replace('\n',' '),'\n')
