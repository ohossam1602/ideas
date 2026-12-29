import sys,re,pathlib
# usage: save.py < text ; blocks start with "=== name | address"
P=pathlib.Path(sys.argv[1]); t=sys.stdin.read()
for b in re.split(r'(?m)^=== ',t)[1:]:
    h,body=b.split('\n',1); n,a=[x.strip() for x in h.split('|',1)]
    (P/f'w2-{n}.txt').write_text(f'ADDRESS: {a}\nREAD ON: 2026-12-29 (as given back by WebFetch, not the raw page)\n{body.strip()}\n','utf-8'); print(n,len(body.split()))
