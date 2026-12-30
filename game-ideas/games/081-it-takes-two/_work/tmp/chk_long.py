import json,re
R={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): R[r['n']]=re.sub(r'\s+',' ',r['text'])
read=set("P340 P312 P146 N631 P732 N986 P753 N215 N142 P343 P240 N836 P280 N344 N860 P15 P458 P765 P368 P702 P322 P131 P59 P132 P231 P82 P8 P831 N796 N489 P755 N47 N126 N338 N236 P451 P68 P338 P262 P248 N675 P434 P655 P4 N116 N5 N689 N238 N992 N918 P494 P502 P786 P70 P137 P176 P662 P306 P660 P674 P87 P19 P492 P748 P975 N795 P963 N891 P704 P169 P154 P749 N749 P768 N809 N509 P728 P364 P843 P951 N649 N698 N71 P297 P607 N566 N693 N539 P67 N972 N613 N272 P16 P293 P676 P724 P882 P587 P499 P849 P599 N866 P362 N560 N911 P445 P60 P510 N241 P244 P126 N170 P677 P869 N251 N723 P542 P94 N668 N800 P432 P817 N609 P162 N617 P646 P422 P795 P404 P41 P488 N103 P537 P42 P76 P185 P517 P705 P758 N454 N225 N316 N122 P680 N29 P993 P482 P33 P545".split())
out=[]
seen=set()
import glob
for f in sorted(glob.glob('[01]*.md')):
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',l):
            n=m.group(1)
            if n in read or n not in R or len(R[n])<=420 or n in seen: continue
            seen.add(n)
            out.append((f[:2],i,n,re.sub(r'\s+',' ',l[max(0,m.start()-130):m.end()+3]).strip(),len(R[n])))
print(len(out))
for o in out: print(o[0],o[1],o[2],o[4],'|',o[3])
