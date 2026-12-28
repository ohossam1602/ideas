# append codes given as "479 STORY ANTI; 480 ANTI; ..." to codes.txt with letter P
import sys
s=sys.stdin.read()
rows=[x.strip() for x in s.replace('\n',' ').split(';') if x.strip()]
have={l.split()[0] for l in open('codes.txt')}
out=[]
for r in rows:
    k='P'+r.split()[0]
    assert k not in have,k
    out.append('P'+r)
open('codes.txt','a').write('\n'.join(out)+'\n')
n=[int(r.split()[0]) for r in rows]
print(len(rows),n[0],n[-1],'missing',sorted(set(range(n[0],n[-1]+1))-set(n)))
