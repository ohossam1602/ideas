import re,glob
man=open('02-content.md',encoding='utf-8').read()
sec=man[man.index('## 4. Goat forms'):man.index('## 5. Things')]
rows=[]
for l in sec.split('\n'):
    if l.startswith('|') and not l.startswith('|---'):
        c=[x.strip() for x in l.strip('|').split('|')]
        if c and c[0] not in ('Form',):
            rows.append(c)
W={}
for f in glob.glob('_work/pages/goatsimulator-wiki-gg-wiki-*.txt'):
    lines=open(f,encoding='utf-8',errors='replace').read().split('\n')
    title=None
    for l in lines:
        m=re.match(r'# (.+?) - Official Goat Simulator Wiki',l)
        if m: title=m.group(1); break
    if not title: continue
    txt=None
    for i,l in enumerate(lines):
        if re.match(r'#+ *Unlock',l.strip()) or l.strip() in ('Unlock Requirement','Unlock Requirements','Unlocking'):
            buf=[]
            for x in lines[i+1:i+40]:
                x=x.strip()
                if not x or x.startswith('- ') and re.match(r'- \d',x) : continue
                if x.startswith('#') or x in ('Abilities','Gallery'): 
                    if buf: break
                    continue
                buf.append(x)
                if len(' '.join(buf))>230: break
            txt=' '.join(buf)
            break
    if txt: W[title]=txt
def key(s): return re.sub(r'[^a-z0-9]','',s.lower().replace('goat','').replace('(mutator)',''))
WK={key(t):(t,v) for t,v in W.items()}
import sys
start,end=int(sys.argv[1]),int(sys.argv[2])
for c in rows[start:end]:
    name=c[0]; how=c[-1] if len(c)>=3 else ''
    hit=WK.get(key(name))
    print('* %s | MANUAL: %s' % (name, how[:110]))
    print('    WIKI: %s' % ((hit[0]+': '+hit[1][:200]) if hit else '-- no page/section'))
print(len(rows),'rows;',len(W),'wiki pages with unlock text')
