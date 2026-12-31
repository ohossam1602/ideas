import sys,importlib.util,pathlib
B=pathlib.Path('/home/user/gmwork/games/070-human-fall-flat')
def run(f,pairs):
    p=B/f; t=p.read_text('utf-8'); ok=True
    for o,n in pairs:
        c=t.count(o)
        if c!=1: print(f,'COUNT',c,':',o[:90]); ok=False; continue
        t=t.replace(o,n)
    p.write_text(t,'utf-8'); print(f,'done',len(pairs),'ok' if ok else 'WITH PROBLEMS')
