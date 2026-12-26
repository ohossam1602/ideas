import re,glob,os,sys
sys.stdout.reconfigure(encoding='utf-8')
b='D:/Omar Games/games/029-zoo-simulator/'
for f in sorted(glob.glob(b+'*.md'))+[b+'images/index.md']:
    L=open(f,encoding='utf-8').read().split('\n'); n=os.path.basename(f); cols=None; inside=False
    for i,l in enumerate(L,1):
        if l.startswith('```'): inside=not inside
        if inside: continue
        if l.startswith('|'):
            c=l.count('|')
            if cols is None: cols=c
            elif c!=cols: print(n,i,'table columns',c,'instead of',cols,l[:80])
        else: cols=None
        for m in re.finditer(r'\b(\w+) \1\b',l,re.I):
            if m.group(1).lower() not in('that','had'): print(n,i,'doubled word',m.group(0))
        if l.count('`')%2: print(n,i,'odd number of backticks',l[:80])
        if l.count('"')%2: print(n,i,'odd number of quotes',l[:100])
        if l.count('(')!=l.count(')'): print(n,i,'brackets',l[:100])
        if '  ' in l.strip() : print(n,i,'double space',l[:60])
        if re.search(r'[\U0001F300-\U0001FAFF]',l): print(n,i,'emoji',l[:60])
        if '—' in l or '–' in l: print(n,i,'long dash',l[:60])
print('proof done')
