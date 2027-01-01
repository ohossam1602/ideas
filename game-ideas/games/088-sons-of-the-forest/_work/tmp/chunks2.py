import json,re,glob,os
B='/home/user/gmwork/games/088-sons-of-the-forest/_work/'
src=open(B+'tmp/chunks.py').read().split("for k in 'NP':")[0]
exec(src)
for f in glob.glob(B+'tmp/[NP]-*.txt'): os.remove(f)
MAX=29300
def blen(s): return len(s.encode())
for k in 'NP':
    cur=b''; i=1; out=[]
    for s in items(k):
        b=(s+'\n').encode()
        while b:
            room=MAX-len(cur)
            if len(b)<=room: cur+=b; b=b''
            elif room>6000:
                cut=b[:room].decode('utf8','ignore').encode()
                cur+=cut; b='(cont) '.encode()+b[len(cut):]; out.append(cur); cur=b''
            else: out.append(cur); cur=b''
    if cur: out.append(cur)
    for i,c in enumerate(out,1): open(B+f'tmp/{k}-{i:02d}.txt','wb').write(c)
    print(k,len(out))
