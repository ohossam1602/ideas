# list numbers in the manual files that appear in no saved text (candidates for unsupported facts)
import io,re,sys,glob,json
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/002-schedule-i/'
src=[]
for p in glob.glob(base+'_work/pages/*.txt')+glob.glob(base+'_work/steam/*')+[base+'_work/notes.md',base+'_work/reviews/raw.jsonl']:
    src.append(io.open(p,encoding='utf-8',errors='replace').read())
src='\n'.join(src)
have=set()
for m in re.finditer(r'\d[\d,\.]*\d|\d',src):
    s=m.group(0)
    have.add(s); have.add(s.replace(',','')); have.add(s.rstrip('.,'))
files=sys.argv[1:]
for f in files:
    for i,l in enumerate(io.open(base+f,encoding='utf-8'),1):
        miss=[]
        t=re.sub(r'`[^`]*`','',l)
        t=re.sub(r'\b[NP]\d{1,4}\b','',t)
        for m in re.finditer(r'(?<![\w\.])\d[\d,\.]*\d|(?<![\w\.])\d{2,}',t):
            s=m.group(0).rstrip('.,')
            if len(s.replace(',','').replace('.',''))<2: continue
            if re.match(r'^(19|20)\d\d$',s): continue
            if s in have or s.replace(',','') in have: continue
            miss.append(s)
        if miss: print(f'{f}:{i} {miss} | {l.strip()[:170]}')
