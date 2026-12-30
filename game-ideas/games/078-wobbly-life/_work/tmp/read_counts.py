# First repair, 2026-12-30: every word hit of these themes was read; the lists name the hits that do NOT count, with the reason.
import re,sys
sys.path.insert(0,'/home/user/gmwork/games/078-wobbly-life/_work/tmp')
from pos import T,P
def hits(key):
    rx=[v for k,v in T.items() if k.startswith(key)][0]
    return [d['n'] for d in P if re.search(rx,' '.join(d['text'].split()),re.I)]
S=lambda s:set(s.replace('\n',' ').replace(',',' ').split())
tick=S("P69 P172 P245 P294 P630 P648 P651 P703 P724")
out={
'price fair':{
 'accident of the word list':S("P155 P225 P244 P267 P316 P326 P361 P377 P514 P647 P650 P761 P771 P870 P873"),
 'worth it, but not about money':S("P29 P118 P231 P322 P362 P367 P387 P400 P418 P480 P572 P622 P629 P633 P658 P685 P728 P890 P937 P952"),
 'says the opposite':S("P88 P108 P229")},
'physics':{
 'complains':S("P219 P804"),
 'names only the kind of game':S("P25 P56 P85 P115 P169 P244 P254 P274 P286 P301 P322 P404 P417 P420 P421 P451 P458 P577 P580 P584 P611 P687 P712 P744 P761 P763")},
'updates/devs':{
 'complains':S("P34 P255 P413 P502 P518 P564 P614 P710 P853 P970"),
 'only waits, wishes or asks':S("P41 P47 P53 P62 P65 P68 P72 P74 P81 P88 P103 P110 P115 P118 P120 P152 P157 P182 P184 P189 P199 P211 P270 P286 P289 P314 P339 P340 P342 P379 P398 P420 P423 P430 P442 P553 P601 P603 P676 P683 P699 P711 P726 P727 P757 P779 P787 P805 P815 P818 P896 P902 P911 P916 P997"),
 'no judgement or another matter':S("P37 P76 P79 P97 P108 P174 P268 P273 P309 P316 P372 P418 P421 P448 P485 P533 P545 P560 P580 P584 P588 P623 P692 P812 P847 P953 P956")},
'split screen':{'cannot get it to run, or another meaning':S("P92 P621 P420 P603 P612 P304"),'reports a fault of it only':S("P20 P109")},
'no violence':{'another meaning or the opposite':S("P193 P420 P791 P515")},
'cute look':{'another meaning or complaint':S("P51 P158 P160 P281 P324 P467 P481 P604 P611 P669 P769 P956"),'tick list only':S("P69 P172 P294 P630 P648 P651 P703 P724")},
'laugh/humour':{'another meaning':S("P17 P361 P374 P588 P589 P826")},
'kids/family':{'accident of the word list or another meaning':S("P5 P90 P149 P160 P286 P301 P304 P350 P359 P374 P400 P422 P488 P489 P507 P509 P578 P611 P669 P732 P761 P779 P786 P967"),'tick list only':S("P69 P172 P294 P630 P648 P651 P703 P724")},
'dress/':{'another meaning, wish or complaint':S("P9 P11 P20 P47 P84 P95 P97 P108 P112 P116 P117 P121 P125 P152 P164 P184 P186 P189 P216 P220 P263 P280 P290 P309 P317 P318 P325 P350 P351 P361 P401 P406 P422 P424 P430 P457 P467 P478 P486 P491 P512 P522 P536 P549 P564 P566 P610 P611 P612 P615 P641 P690 P706 P737 P765 P769 P770 P777 P785 P812 P845 P861 P869 P897 P901 P902 P911 P928 P967")},
'jobs/variety':{'names them only, wishes, complains or means something else':S("P13 P17 P28 P30 P32 P37 P40 P41 P47 P63 P65 P67 P68 P76 P91 P97 P111 P112 P115 P118 P125 P136 P144 P152 P160 P163 P165 P174 P177 P184 P185 P193 P199 P211 P214 P245 P254 P293 P311 P328 P332 P342 P350 P351 P355 P374 P401 P409 P427 P435 P441 P442 P458 P466 P473 P477 P493 P502 P512 P514 P518 P533 P553 P565 P566 P579 P610 P611 P637 P641 P655 P656 P687 P744 P770 P778 P789 P799 P820 P835 P845 P869 P870 P906 P912 P914 P916 P920 P936 P955 P958")},
}
for k,v in out.items():
    h=set(hits(k)); left=set(h)
    print(k,'hits',len(h))
    for r,s in v.items():
        miss=s-h
        print('   -',len(s&h),r,('NOT HITS '+' '.join(sorted(miss))) if miss else '')
        left-=s
    print('   =',len(left), '(of these also a tick list: %d)'%len(left&tick))
