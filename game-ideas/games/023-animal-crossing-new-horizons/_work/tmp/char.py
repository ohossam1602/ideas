import re,sys,glob,os
D=r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\pages'
for k in sys.argv[1:]:
    p=glob.glob(os.path.join(D,'nookipedia-com-wiki-'+k+'-*.txt'))
    if not p: print('##',k,'NONE'); continue
    lines=[l.strip() for l in open(p[0],encoding='utf-8').read().split('\n')]
    prose=[l for l in lines if len(l)>90 and not l.startswith(('|','-','!','#'))]
    print('##',k)
    for l in prose[:2]: print('  ',l[:330])
    ap=[l for l in prose if re.search(r'\b(is a|appearance|wears|personality|speaks|catchphrase)\b',l,re.I)]
    for l in ap[1:3]: print('  *',l[:260])
