import re,sys,glob
w=int(sys.argv[1])
for p in sys.argv[2:]:
    print('==',p)
    for f in sorted(glob.glob('0*.md')+glob.glob('1*.md')+['images/index.md']):
        for i,l in enumerate(open(f,encoding='utf-8'),1):
            for m in re.finditer(p,l,re.I):
                print(' %s:%d ...%s...'%(f[:9],i,l[max(0,m.start()-w):m.end()+w].strip()))
