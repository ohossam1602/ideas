import re,sys,glob
base='/home/user/gmwork/games/091-grounded/'
for a in sys.argv[1:]:
    print('=====',a)
    for f in sorted(glob.glob(base+'[01]*.md'))+[base+'images/index.md']:
        for i,l in enumerate(open(f,encoding='utf8'),1):
            for m in re.finditer(r'\b'+a+r'\b',l):
                s=max(0,m.start()-170); print(f.split('/')[-1][:2],i,'|',l[s:m.end()+25].strip().replace('\n',' '))
