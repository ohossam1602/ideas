import re
L=open('/home/user/gmwork/games/085-raft/_work/tmp/tails-positive.txt',encoding='utf-8').read().split('\n')
out=[]
for l in L:
    h,_,t=l.partition(': …')
    t=re.sub(r'(?:\( ?\)|☐|□|❌|\[ ?\]|⬜|🔲|◻️?)[^()☐□❌\[\]⬜🔲◻✅☑✔✓■/]{0,120}','',t)
    t=re.sub(r'https?://\S+','',t)
    t=re.sub(r'([-=~_*#/\. ])\1{2,}',r'\1',t)
    t=re.sub(r'\s+',' ',t)
    if len(t)>150: out.append(h+': '+t)
tot=sum(len(x.encode()) for x in out)
print(len(L),len(out),tot,sum(map(len,out)))
n=1;cur=[];s=0
for x in out:
    b=len(x.encode())
    if s+b>66000 and cur:
        open('t-pos-%02d.txt'%n,'w',encoding='utf-8').write('\n'.join(cur)); n+=1;cur=[];s=0
    cur.append(x); s+=b
open('t-pos-%02d.txt'%n,'w',encoding='utf-8').write('\n'.join(cur)); print(n)
