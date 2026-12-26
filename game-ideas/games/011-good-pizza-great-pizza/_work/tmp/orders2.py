import re,sys
sys.stdout.reconfigure(encoding='utf-8')
seen=set();c=0
for line in open('../reviews.tsv',encoding='utf-8',errors='replace'):
    p=line.rstrip('\n').split('\t')
    if len(p)<8: continue
    n,date,lang,text=p[0],p[2],p[5],'\t'.join(p[7:])
    if lang!='english': continue
    t=text.replace('\\n',' ').replace('\\','')
    for m in re.finditer(r"([^.!?]{0,60}\b(?:customer|person|guy|lady|someone|people|they|he|she|order|orders)\b[^.!?]{0,40}\b(?:says?|asks?|asked|said|wants?|wanted|like|order(?:s|ed)?|means?|meant)\b[^.!?]{0,20}['\"“‘][^'\"”’]{8,200}['\"”’][^.!?]{0,120})",t,re.I):
        q=re.sub(r'\s+',' ',m.group(1)).strip()
        if q[:50] in seen: continue
        seen.add(q[:50]); c+=1
        print(n,date[:7],'|',q[:330])
print(c)
