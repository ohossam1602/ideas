import sys, re, io, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reviews')
txt = ''
for f in ('prologue-negative-01.txt','prologue-positive-01.txt','prologue-positive-02.txt'):
    txt += open(os.path.join(base,f),encoding='utf-8').read() + '\n'
parts = re.split(r'(?m)^(?=N?PQ\d+ \[|NQ\d+ \[)', txt)
d = {}
for p in parts:
    m = re.match(r'([NP]Q\d+) \[', p)
    if m: d[m.group(1)] = p.strip()
if sys.argv[1] == 'show':
    mx = int(sys.argv[3]) if len(sys.argv)>3 else 3000
    for k in sys.argv[2].split(','):
        print(d.get(k,'?? '+k)[:mx]); print('---')
else:
    rx = re.compile(sys.argv[2], re.I); b=int(sys.argv[3]); a=int(sys.argv[4]); n=0
    for k,p in d.items():
        m = rx.search(p, p.find(']')+1)
        if m:
            n+=1; print(p[:p.find(']')+1], '...'+p[max(p.find(']')+1,m.start()-b):m.end()+a].replace('\n',' ')+'...')
    print('HITS', n, 'of', len(d))
