import re,glob,sys
pat=re.compile(sys.argv[1]); w=int(sys.argv[2]) if len(sys.argv)>2 else 70
lim=int(sys.argv[3]) if len(sys.argv)>3 else 200
n=0
for f in sorted(glob.glob('/home/user/gmwork/games/067-overcooked-2/_work/tmp/full-*.txt')):
    t=open(f,encoding='utf8',errors='replace').read()
    cur=''
    heads=[(m.start(),m.group(1)) for m in re.finditer(r'(?m)^\W*([NP]\d{1,3})\b',t)]
    import bisect
    pos=[h[0] for h in heads]
    for m in pat.finditer(t):
        i=bisect.bisect_right(pos,m.start())-1
        h=heads[i][1] if i>=0 else '?'
        s=t[max(0,m.start()-w):m.end()+w].replace('\n',' ')
        print(h,'|',s); n+=1
        if n>=lim: sys.exit()
