import re,json
t=open('pages/wemod-com-cheats-viscera-cleanup-detail-trainers-achievements-6ab25.txt',encoding='utf-8').read()
t=t.split('### 85 achievements % of all players',1)[1]
lines=[l.strip() for l in t.split('\n') if l.strip()]
out=[];i=0
while i+2<len(lines):
    name,desc,pct=lines[i],lines[i+1],lines[i+2]
    if re.match(r'^<?\d+(\.\d+)?%$',pct):
        out.append((name,desc,pct));i+=3
    else:
        i+=1
print(len(out))
for n,(a,d,p) in enumerate(out,1):
    print(f"{n}|{a}|{d[:80]}|{p}")
json.dump(out,open('tmp/ach.json','w',encoding='utf-8'),ensure_ascii=False)
