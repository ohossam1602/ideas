import re,sys
sys.stdout.reconfigure(encoding='utf-8')
wiki={}; fn={}; sec='cs'
for l in open('_work/aw-16-recipes.txt',encoding='utf-8'):
    if 'Food Network' in l and l.startswith('###'): sec='fn'
    if l.startswith('###') and '2022' in l: sec='hw'
    m=re.match(r'\| #(\d+)[.,](\d+) \|(.*)',l)
    if not m: continue
    c=[x.strip() for x in m.group(3).split('|')]
    n,k=int(m.group(1)),int(m.group(2))
    rank=re.sub(r'\D','',c[0]); buy,pay,fame,cp=c[2],c[3],c[4],c[5]; chil=c[6].count('\U0001F336')
    (wiki if sec=='cs' else fn)[(n,k)]=(rank,buy,pay,fame,cp,str(chil))
txt=open('02-content.md',encoding='utf-8').read()
bad=0; seen=0
for line in txt.split('## 4. Dishes of the main game')[1].split('### Eight recipes')[0].split('\n'):
    m=re.match(r'\| (\d+) \|',line)
    if not m: continue
    no=int(m.group(1)); cells=line.split('|')[2:]
    for k,cell in enumerate(cells,1):
        for t in re.findall(r'\((\d+); ([\d-]+); (\d+); (\d+); (\d+); (\d+)\)',cell):
            r,b,p,f,c,h=t; b='0' if b=='-' else b
            w=wiki.get((no,k)); seen+=1
            if not w: print('NO WIKI',no,k,t); bad+=1; continue
            wb='0' if w[1] in ('','0') else w[1]
            if (r,b,p,f,c,h)!=(w[0],wb,w[2],w[3],w[4],w[5]): print('DIFF',no,k,'file',(r,b,p,f,c,h),'wiki',w); bad+=1
print('main rows checked',seen,'bad',bad)
# Food Network
seg=txt.split('## 5. Dishes of the Food Network add-on')[1].split('## 6. Foods')[0]
i=0; bad2=0; seen2=0
for line in seg.split('\n'):
    cells=[x.strip() for x in line.split('|')[1:-1]]
    if len(cells)!=2 or cells[0] in ('Simple','---'): continue
    i+=1
    for k,cell in enumerate(cells,1):
        m=re.search(r'\(([\d; ]+)\)\s*$',cell)
        if not m: print('noparse',cell); continue
        v=[x.strip() for x in m.group(1).split(';')]
        w=fn.get((i,k)); seen2+=1
        if not w: print('NO WIKI fn',i,k); bad2+=1; continue
        exp=(w[0],w[2],w[3],w[4],w[5]) if len(v)==5 else (w[2],w[3],w[4],w[5])
        if tuple(v)!=exp: print('DIFF fn',i,k,'file',v,'wiki',w); bad2+=1
print('fn rows checked',seen2,'bad',bad2)
