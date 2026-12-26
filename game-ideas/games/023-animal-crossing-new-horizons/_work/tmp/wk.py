import re,glob,os,sys
D=r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\pages'
def show(slug, n=1700):
    p=glob.glob(os.path.join(D,'en-wikipedia-org-wiki-'+slug+'-*.txt'))[0]
    t=open(p,encoding='utf-8').read()
    lines=[l.strip() for l in t.split('\n') if l.strip()]
    # lead
    lead=[l for l in lines if len(l)>150 and not l.startswith(('|','-','#'))][:1]
    print('##',slug)
    print('LEAD:',lead[0][:420] if lead else '')
    # reception section
    idx=[i for i,l in enumerate(lines) if re.match(r'^## (Reception|Critical reception)',l)]
    if idx:
        sec=[]
        for l in lines[idx[0]+1:]:
            if l.startswith('## '): break
            if len(l)>120 and not l.startswith(('|','-','#')): sec.append(l)
        print('REC:',' '.join(sec)[:n])
for s in sys.argv[1:]: show(s)
