import re,sys,glob
sys.stdout.reconfigure(encoding="utf-8")
sec=None; hdr=None; names=[]
for line in open('02-content.md',encoding='utf-8'):
    line=line.rstrip('\n')
    if line.startswith('## '): sec=line[3:]; hdr=None; continue
    if line.startswith('|'):
        c=[x.strip() for x in line.strip('|').split('|')]
        if hdr is None: hdr=c; continue
        if set(''.join(c))<=set('-: '): continue
        if 'What it is like' in hdr:
            v=c[hdr.index('What it is like')]
            if v in ('','-'): names.append((sec[:2],c[1]))
    else: hdr=None
print(len(names))
docs={f:open(f,encoding='utf-8',errors='ignore').read() for f in glob.glob('_work/pages/*.txt')+glob.glob('_work/steam/*.md')+glob.glob('_work/reviews/*.txt')}
hit=0
for s,n in names:
    pat=re.compile(re.escape(n).replace("\\'","['’]").replace("'","['’]"),re.I)
    found=[]
    for f,t in docs.items():
        for m in pat.finditer(t):
            line=t[t.rfind('\n',0,m.start())+1:t.find('\n',m.end())]
            if line.startswith('### ') or line.startswith('|'): continue
            found.append((f.split('\\')[-1][:40],line.strip()[:230]))
    if found:
        hit+=1; print(f'[{s}] {n} :: {len(found)}'); 
        for f,l in found[:2]: print('     ',f,'|',l)
print('names with any mention outside lists:',hit)
