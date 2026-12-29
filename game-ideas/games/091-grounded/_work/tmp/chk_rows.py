import os
fd='/home/user/gmwork/games/091-grounded/'
S={}; n=0
for l in open(fd+'_work/tmp/chk_rows2.txt',encoding='utf8'):
    c=[x.strip() for x in l.rstrip('\n').split('|')]
    if len(c)!=4: print('BAD',len(c),l[:100]); continue
    f,o,w,s=c
    if f not in S: S[f]=open(fd+f,encoding='utf8').read()
    k=S[f].count(o); n+=1
    if k!=1: print(k,f,'|',o)
    else: S[f]=S[f].replace(o,w)
print(n,'rows')
