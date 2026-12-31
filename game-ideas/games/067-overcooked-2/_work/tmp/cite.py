import re,glob,sys
b='/home/user/gmwork/games/067-overcooked-2/'
seen=set("""P214 P223 P334 P231 P1 P30 P69 P98 P132 P574 P649 P699 P728 P902 N44 N49 N64 N94 N95 N962 N141 N105 P349 P311 P166 P141 P313 P2 P19 P338 P461 P543 P356 P433 N548 N403 N492 P100 N839 P300 P353 P254 P925 N180 N213 N219 N221 N948 P163 P535 P616 P54 P139 P906 P635 P749 P545 N10 N55 P604 P621 N345 P209 P192 N765 P17 N860 N312 N429 P520 P171 N245 P294 P102 P26 N66 P22 N943 N503 P919 P900 N746 N196 N90 N86 N76 N63 N99 P124 P133 P298 N627 P232 N483 P924 P584 P617 P187 N709 P404 P917 P493 N652 P607 N521 N565 N524 N816 N918 P27 N646 N339 N430 N956 N954 N574 N791 N832 N57 N18 N947 N888 N519 N121 N547 N693 P803 P421 N867 N197 P257 N887 N822 N836 N857 N859 N971 N402 P929 P987 P990 P939 P350 P398 P406 P412 P75 P285 P11 P162 P926 P236 P571 N34 N125 N48 P983 P845 N803 P709 P390 N900 P151 N544 P748 P235 P36 N229 N471 N473 N480 N510 N516 N671 N694 N684 N756 N801 N880 N907 N952 N294 N279 N980 N37 N237 N700 P742 P598 P874 P215 N314 N318 N575 N983 N107 N148 N326 N374 N567 N597 N631 N707 N712 N818 N928 N690 N802 N805 N951 N921 N885 N641 N572 N227 N264 N138 N449 N453 N327 N322 N228 N306 N620 N678 N45 N46 N895 P199 P554 P715 P378 P570 P634 P783 P791 P798 P972 N366 N242 N310 N67 N77 N112 N591 N677 N623 N751 N438 N194 N871 N976 N959 N122 P40 P801 N295 P91""".split())
D={}
for f in sorted(glob.glob(b+'_work/tmp/full-*.txt')):
    t=open(f,encoding='utf8',errors='replace').read()
    ms=list(re.finditer(r'(?m)^\[([NP]\d{1,3}) ',t))
    for i,m in enumerate(ms):
        D[m.group(1)]=t[m.start():ms[i+1].start() if i+1<len(ms) else len(t)].replace('\n',' ')
C={}
for f in sorted(glob.glob(b+'*.md')):
    s=open(f,encoding='utf8').read().replace('\n',' ')
    for m in re.finditer(r'\b([NP]\d{1,3})\b',s):
        if m.group(1) in seen: continue
        C.setdefault(m.group(1),[]).append(f.split('/')[-1][:2]+': '+s[max(0,m.start()-110):m.end()+5])
print(len(C))
for k in sorted(C,key=lambda x:(x[0],int(x[1:]))):
    print('##',k); 
    for c in C[k][:2]: print('  >',c[:150])
    print('  =',D.get(k,'?')[:int(sys.argv[1])])
