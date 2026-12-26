import re,sys
sys.stdout.reconfigure(encoding="utf-8")
sec=None; hdr=None; stats={}
for line in open('02-content.md',encoding='utf-8'):
    line=line.rstrip('\n')
    if line.startswith('## '): sec=line[3:]; hdr=None; continue
    if line.startswith('|'):
        c=[x.strip() for x in line.strip('|').split('|')]
        if hdr is None: hdr=c; continue
        if set(''.join(c))<=set('-: '): continue
        if 'What it is like' in hdr:
            i=hdr.index('What it is like')
            v=c[i] if i<len(c) else ''
            s=stats.setdefault(sec,[0,0,0]); s[0]+=1
            if v in ('','-','—'): s[1]+=1
            elif v.lower().startswith('plan not found'): s[2]+=1
    elif not line.startswith('|'):
        hdr=None
for k,v in stats.items(): print(k,'houses',v[0],'empty',v[1],'plan-not-found-only',v[2])
