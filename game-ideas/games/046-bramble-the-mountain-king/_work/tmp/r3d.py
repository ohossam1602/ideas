import json,re
B='/home/user/gmwork/games/046-bramble-the-mountain-king/_work/'
d={}
for l in open(B+'reviews/raw.jsonl'):
    x=json.loads(l); d[x['n']]=x
p=re.compile(r'without (dying|a (single )?death|dying)|no[- ]death|survivor|survival ach|not dying|one life|ohne (zu )?(sterben|tod)|без смерт|не умер|一命|不死|sem morrer|sin morir|без збереж|실적|업적|도전과제|トロフィ|実績|全成就|achievement|ачивк|logros|conquista|Errungenschaft|succès',re.I)
for n in 'P42 P81 P110 P125 P126 P132 P134 P163 P171 P213 P214 P233 P285 P327 P440 P492 P580 P683 P689 P718 P719 P772 P827 P862 P870 P926 P945 P948 P970 P976 P1022 P1039 P1080'.split():
    t=d[n]['text'].replace('\n',' '); ms=[m.start() for m in p.finditer(t)]
    out=[];last=-999
    for m in ms:
        if m-last>160: out.append(t[max(0,m-90):m+230]); last=m
    print('##',n,d[n]['language'],' ... '.join(out[:3]))
