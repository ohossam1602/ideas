import json,random,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')]
random.seed(99)
T='/home/claude/gmwork/games/099-the-witness/_work/tmp/'
for k,f in(('negative','wn'),('positive','wp')):
    S=random.sample([d for d in R if d['kind']==k],100); S.sort(key=lambda d:int(d['n'][1:]))
    i=1;o=''
    def fl():
        global o,i
        open(T+f'{f}{i}.txt','w').write(o); print(f,i,len(o),len(o.encode())); i+=1;o=''
    for d in S:
        t=f"[{d['n']} {d['language'][:4]}] "+re.sub(r'\s+',' ',d['text'])+'\n'
        if len((o+t).encode())>27500 and o: fl()
        o+=t
    fl()
