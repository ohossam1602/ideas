import sys,glob,re,os
os.chdir(r'D:\Omar Games\games\052-hello-neighbor\_work\pages')
def clean(t):
    L=t.split('\n')
    # cut head up to jump line
    for i,l in enumerate(L):
        if 'Jump to navigation' in l: L=L[i+1:]; break
    out=[]; skip=False
    for l in L:
        s=l.strip()
        if s.startswith('View or edit this template') or s.startswith('Retrieved from') or s.startswith('Categories:'): break
        if not s or s.startswith('Load video') or 'youtube' in s.lower(): continue
        if re.match(r'^- \d+(\.\d+)* ',s): continue
        if s.startswith('## Contents') or 'This page is a Stub' in s or 'Privacy Policy' in s: continue
        if s in ('## Gallery',): skip=True; continue
        if skip and s.startswith('## '): skip=False
        if skip and len(s)<80: continue
        out.append(s)
    return '\n'.join(out)
res=[]
for n in sys.argv[1:]:
    fs=sorted(glob.glob('helloneighbor-wiki-gg-wiki-'+n+'-?????.txt')) or sorted(glob.glob(n+'*.txt'))
    if not fs: res.append('######## MISSING '+n); continue
    t=clean(open(fs[0],encoding='utf-8').read())
    res.append('######## %s (%d chars)\n%s'%(n,len(t),t))
open(r'..\tmp\facts.txt','w',encoding='utf-8').write('\n'.join(res))
print([ (r.split('\n')[0]) for r in res])
