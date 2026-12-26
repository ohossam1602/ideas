import re,json,sys,glob,os
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/028-animal-shelter-simulator/'
rv={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d
done=set('P812 P422 N364 P62 N184 P245 P20 P30 P11 P673 N365 P9 P272 P331 P459 P320 P5 N489 N60 N293 P417 P127 P486 P990 P835 P466 N452 N268 N153 P532 N108 P566 N430 P866 P449 P26 N483 P827 P815 N366 P152 P151 P309 N389 N5 N511 P615 P226 P469 P182 N28 P359 P399 P401 N83 P769 P828 N114 N1 P1 P2 P301 P518 P879 P43 P44 P149 P518'.split())
seen={}
for f in sorted(glob.glob(base+'[01]*.md')):
    name=os.path.basename(f)
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,3})\b',line):
            n=m.group(1)
            if n not in rv or n in done or n in seen: continue
            pre=line[max(0,m.start()-60):m.start()]
            if '"' in pre and pre.rstrip(' (').endswith(('"','" ','",','".')): continue
            seen[n]=(name[:2],i,line[max(0,m.start()-120):m.end()+10].strip())
print(len(seen))
keys=list(seen)
a,b=int(sys.argv[1]),int(sys.argv[2])
for n in keys[a:b]:
    nm,i,ctx=seen[n]
    print('==',n,nm,i,'::',ctx)
    print('   R',rv[n]['language'][:3],len(rv[n]['text']),':',rv[n]['text'][:210].replace('\n',' '))
