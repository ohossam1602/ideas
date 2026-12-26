exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=200):
    r=N[i]; t=r['text'].replace('\n',' ')
    for m in list(re.finditer(rx,t,re.I))[:3]:
        print(i,r['language'],'|',t[max(0,m.start()-w):m.end()+w])
    if not re.search(rx,t,re.I): print(i,'NO MATCH',rx,'len',len(t),t[:200])
around('N776','expensive|option')
around('N149','record|phone|tune|jingle|recorder')
around('P720','satisfac|constant')
around('P707','penn')
