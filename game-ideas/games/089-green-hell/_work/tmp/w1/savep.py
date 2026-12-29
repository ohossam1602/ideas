import re,sys
t=open(sys.argv[1]).read()
n=0
for b in re.split(r'(?m)^@@@ ',t)[1:]:
    h,body=b.split('\n',1); name,url=h.split(' ',1)
    open('../../pages/w1-'+name+'.txt','w').write(f'ADDRESS: {url.strip()}\nREAD ON: 2026-12-29 (as given back by WebFetch, not the raw page)\n'+body.strip()+'\n'); n+=1
print(n)
