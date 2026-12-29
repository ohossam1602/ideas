import json,re,sys,glob
kind=sys.argv[1]; mn=int(sys.argv[2])
R={}
for l in open('/home/user/gmwork/games/085-raft/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R[r['n']]=r
out=[]
for f in sorted(glob.glob('/home/user/gmwork/games/085-raft/_work/reviews/%s-0*.txt'%kind)):
    for l in open(f,encoding='utf-8'):
        m=re.match(r'\[([NP]\d+) \|',l); c=re.search(r'\[\+(\d+) characters\]\s*$',l)
        if m and c and int(c.group(1))>=mn:
            r=R[m.group(1)]; t=re.sub(r'\s+',' ',r['text']).strip()
            k=int(c.group(1)); out.append('%s|%s|%sh: …%s'%(r['n'],r['date'][:7],r['hours_then'],t[-k-15:]))
s='\n'.join(out); open('/home/user/gmwork/games/085-raft/_work/tmp/tails-%s.txt'%kind,'w',encoding='utf-8').write(s)
print(kind,len(out),len(s))
