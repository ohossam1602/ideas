import io,re,sys
s=io.open('news_clean.txt',encoding='utf-8').read()+'\n'+io.open('news_rest.txt',encoding='utf-8').read()
blocks=re.split(r'^### ',s,flags=re.M)
for pat in sys.argv[1:]:
    print('=====',pat)
    n=0
    for b in blocks:
        m=re.search(pat,b,re.I)
        if m:
            head=b.split('\n',1)[0]
            print(head[:80],'::',re.sub(r'\s+',' ',b[max(0,m.start()-160):m.end()+160]))
            n+=1
            if n>=4: break
