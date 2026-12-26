exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=220):
    r=N[i]; t=r['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,r['language'],'|',t[max(0,m.start()-w):m.end()+w] if m else t[:300])
around('N345','bat'); around('N460','Baseball'); around('N489','bat'); around('N664','球棒')
