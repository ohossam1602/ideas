import json,sys
want=("N14 N43 N73 N77 N79 N90 N93 N114 N136 N177 N194 N263 N273 N291 N315 N338 N344 N351 N356 N453 N472 N490 N509 N523 N571 N695 N736 N738 N763 N789 N798 N887 N888 N895 N903 N935 N951 N953 N991 N994 "
"P4 P7 P34 P35 P43 P54 P68 P73 P80 P93 P97 P103 P157 P201 P277 P284 P308 P322 P336 P364 P401 P419 P483 P564 P583 P600 P616 P652 P727 P745 P747 P780 P784 P826 P904 P910 P913 P918 P967 P970 P973 P975 P976 P981 P991 P993").split()
d={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); d[r['n']]=r
out=[]
for n in want:
    r=d[n]; t=' '.join(r['text'].split())
    cut=1200 if r['helpful']>=5 else 300
    # print from the cut point
    out.append(f"[{n} {r['date']} {r['hours_then']}h {r['language']} helpful {r['helpful']} len {len(t)}] ...{t[cut-40:cut+3600]}")
open('tails.txt','w',encoding='utf-8').write('\n'.join(out))
print(len(out), sum(len(x) for x in out))
