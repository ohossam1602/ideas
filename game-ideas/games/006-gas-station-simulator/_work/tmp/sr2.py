import io,re,sys
s=io.open('similar_reviews.txt',encoding='utf-8').read()
secs=re.split(r'^===== ',s,flags=re.M)
for sec in secs[1:]:
    name=sec.split('\n',1)[0]
    if 'Gas Station Manager' in name: continue
    body=sec.split('\n',1)[1]
    for r in re.split(r'\n(?=(?:POS|NEG) \d+ helpful)',body):
        r=re.sub(r'\s+',' ',r)
        for m in re.finditer(r'gas station sim',r,re.I):
            print(name.split(' (')[0],'|',r[:3],'|',r[max(0,m.start()-200):m.end()+200])
            break
