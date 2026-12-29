import re,sys
t=open('/home/user/gmwork/games/091-grounded/_work/tmp/f5.txt',encoding='utf-8').read()
parts=re.split(r'(?m)^(?=\[[NP]\d+ )',t)
d={re.match(r'\[([NP]\d+)',p).group(1):p.replace('\n',' / ') for p in parts if p.startswith('[')}
n=sys.argv[1]; w=int(sys.argv[2])
last=-1
for m in re.finditer(sys.argv[3],d[n],re.I):
    if m.start()<last: continue
    print(n,'..',d[n][max(0,m.start()-w):m.end()+w]); last=m.end()+w
