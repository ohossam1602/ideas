import re,json,glob
R={}
for l in open('_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l)
    if d.get('n'): R[d['n']]=d
seen=set("P295 P312 P158 P155 P634 P347 P190 P333 P269 P542 P472 P516 P561 P776 P870 P897 N1023 N1031 N1040 N1085 N696 N583 N784 N809 N469 N435 N848 P360 P363 P438 P354 P574 P595 N550 N632 N642 N659 N895 N915 P357 P756 P789 P372 P221 P164 P346 P183 P159 P107 P315 P371 N374 N247 N552 P179 P335 N385 P402 N526 P122 P214 N128 P505 N485 N878 N743 N887 P611 N497 P540 P273 P426 P144 P263 P718 P750 P145 P552 P410 P522 N509 N537 N989 P933 P508 P548 P598 P920 P343 P359 P547 N1013 N1058 N346 N656 P208 P352 P406 P813 P706 N368".split())
cnt={}
for f in sorted(glob.glob('[01]*.md')):
    for i,l in enumerate(open(f,encoding='utf8'),1):
        for m in re.finditer(r'\b([NP]\d{1,4})\b',l):
            if m[1] in R and len(R[m[1]]['text'])>=900 and m[1] not in seen:
                cnt.setdefault(m[1],[]).append((f[:2],i,l[max(0,m.start()-170):m.end()+15].replace('\n',' ')))
print(len(cnt))
for k,v in sorted(cnt.items(),key=lambda x:(x[0][0],int(x[0][1:]))):
    print('##',k,R[k]['language'],len(R[k]['text']))
    for a in v[:5]: print('   ',a[0],a[1],a[2])
