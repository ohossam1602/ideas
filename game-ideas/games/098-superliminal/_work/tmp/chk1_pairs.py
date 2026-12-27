import re,json,glob,os,sys
base='/home/user/gmwork/games/098-superliminal/'
rv={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); rv[d.get('n')]=d
lo,hi=int(sys.argv[1]),int(sys.argv[2]); part,parts=int(sys.argv[3]),int(sys.argv[4])
seen=set('P68 P34 P110 P127 P632 P699 P615 P592 P569 P730 N1011 N925 N853 N850 P896 N386 N578 P436 P827 P829 P310 P606 P64 P249 N877 N202 N223 P160 P27 P95 P752 P475 N697 N1001 N781 N947 N134 P389 P93 P22 P360 P139 P191 N126 N845 P748 P336 P557 P517 P282 P609 P99 P866 N72 N959 P31 N414 P566 P126 P884 N194 P20 P143 N478 N102 N530 N481 N142 N238 N557 N286 P881 N439 N431 N492 P212 N976 N967 P872 P124 P67'.split())
use={}
for f in sorted(glob.glob(base+'[01]*.md')):
    b=os.path.basename(f)[:2]
    if b=='12': continue
    for i,line in enumerate(open(f,encoding='utf8'),1):
        for m in re.finditer(r'\b[NP]\d{1,4}\b',line):
            x=m.group(0)
            if x in seen: continue
            s=line[max(0,m.start()-110):m.end()+4].strip()
            use.setdefault(x,[]).append(f'{b}:{i} …{s}')
ks=[k for k in sorted(use,key=lambda z:(z[0],int(z[1:]))) if lo<=len(rv[k]['text'])<hi]
ks=[k for j,k in enumerate(ks) if j%parts==part]
print(len(ks))
for k in ks:
    print(f"## {k} [{rv[k]['date']} {rv[k]['language'][:4]}] "+' || '.join(use[k][:4])); print('   '+rv[k]['text'].replace('\n',' / ')); print()
