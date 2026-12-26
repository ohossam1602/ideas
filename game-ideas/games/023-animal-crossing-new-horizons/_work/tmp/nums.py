import re,glob,os,sys
base=r'D:\Omar Games\games\023-animal-crossing-new-horizons'
src=''
for f in glob.glob(os.path.join(base,'_work','pages','*.txt')):
    src+=open(f,encoding='utf-8',errors='replace').read()+'\n'
src+=open(os.path.join(base,'_work','reviews','raw.jsonl'),encoding='utf-8').read()
srcn=src.replace(',','')
files=sys.argv[1].split(',')
for fn in files:
    lines=open(os.path.join(base,fn),encoding='utf-8').read().split('\n')
    for i,l in enumerate(lines,1):
        miss=[]
        for tok in re.findall(r'(?<![\w.])\d[\d,]*(?:\.\d+)?',l):
            t=tok.rstrip(',').replace(',','')
            if len(t.replace('.',''))<2: continue
            if re.search(r'(?<![\d.])'+re.escape(t)+r'(?![\d])',srcn) is None: miss.append(tok)
        if miss: print('%s:%d %s :: %s'%(fn[:2],i,miss,l[:200]))
