import json,re,sys
r=[json.loads(l) for l in open('/home/claude/gmwork/games/103-firewatch/_work/reviews/raw.jsonl')]
pat=re.compile(sys.argv[1],re.I); n=int(sys.argv[2]) if len(sys.argv)>2 else 30; w=int(sys.argv[3]) if len(sys.argv)>3 else 130
c=0;neg=pos=0;seen=0
for x in r:
    m=list(pat.finditer(x['text']))
    if m:
        if x['kind'][0]=='n':neg+=1
        else:pos+=1
        if c<n:
            for k in m[:2]:
                print(x['n'],x['language'][:4],'|',x['text'][max(0,k.start()-w):k.end()+w].replace('\n',' '));
            c+=1
print('REVIEWS neg',neg,'pos',pos)
