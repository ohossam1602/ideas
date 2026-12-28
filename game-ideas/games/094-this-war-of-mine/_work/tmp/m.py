import json,sys,collections
R=[json.loads(l) for l in open(sys.argv[1])]
for k in('negative','positive'):
    r=[x for x in R if x['kind']==k]
    L=sorted((len(x['text']) for x in r),reverse=True)
    print(k,len(r),sum(L),L[:15],[sum(1 for a in L if a>t) for t in(300,500,1000,2000,4000)], 'bytes',sum(len(x['text'].encode()) for x in r))
    c=collections.Counter()
    for x in r:c[x['language']]+=len(x['text'])
    print(c.most_common(12))
    print('sum first 2000',sum(min(2000,a) for a in L),sum(min(1200,a) for a in L))
