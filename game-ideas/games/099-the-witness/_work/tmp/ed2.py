import re,glob
B='/home/claude/gmwork/games/099-the-witness/'
p=B+'09-what-players-disliked.md'; s=open(p).read()
a='what is left differs: most who looked found an older save from just before (N579, N587, P95, P198);'
assert s.count(a)==1
s=s.replace(a,'what is left differs: N579, N587, P95, P198 and P272 found an older save from just before;'); open(p,'w').write(s)
M={'08':{5:6,6:7,7:5,9:10,10:9},'09':{7:8,8:7,19:11,11:12,12:14,14:18,15:17,16:19,17:15,18:16}}
for k,f in(('08','08-what-players-liked.md'),('09','09-what-players-disliked.md')):
    s=open(B+f).read()
    parts=re.split(r'(?m)^(?=### \d+\. |## )',s)
    idx=[i for i,x in enumerate(parts) if x.startswith('### ')]
    secs={}
    for i in idx:
        n=int(re.match(r'### (\d+)',parts[i])[1]); m=M[k].get(n,n)
        assert m not in secs
        secs[m]=re.sub(r'^### \d+\.',f'### {m}.',parts[i])
    assert sorted(secs)==list(range(1,len(idx)+1)),sorted(secs)
    for i,m in zip(idx,sorted(secs)): parts[i]=secs[m].rstrip('\n')+'\n\n'
    open(B+f,'w').write(''.join(parts))
for f in glob.glob(B+'[01]*.md')+[B+'images/index.md']:
    s=open(f).read()
    t=re.sub(r'(?<![\d-])(0[89])-(\d{1,2})(?![\d-])',lambda m:f"{m[1]}-{M[m[1]].get(int(m[2]),int(m[2]))}",s)
    if f.endswith('09-what-players-disliked.md'):
        print(re.findall(r'[^\n]*(?:point \d+|\(point)[^\n]*',t))
    if t!=s: open(f,'w').write(t); print(f[-30:])
