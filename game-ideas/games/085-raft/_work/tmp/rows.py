import re
t=open('/home/user/gmwork/checks/085-1.md',encoding='utf-8').read()
s=t[t.index('## Exact corrections'):t.index('## Small things')]
n=v=0
for l in s.split('\n'):
    m=re.match(r'\| (\S+\.md) \| (.*) \|$',l)
    if not m: continue
    p=m.group(2).split(' | '); n+=1
    f=open('/home/user/gmwork/games/085-raft/'+m.group(1),encoding='utf-8').read()
    old,new=p[0],p[1]
    if new in f: v+=1
    else: print(m.group(1),'| old still:',old in f,'|',new[:110])
print(n,v)
