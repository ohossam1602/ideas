import io,re
s=io.open('similar_reviews.txt',encoding='utf-8').read()
secs=re.split(r'^===== ',s,flags=re.M)
q={'Supermarket Simulator':r'co-?op|multiplayer|price|performance|cashier',
'House Flipper':r'relax|shallow|repetit|satisf|DLC',
'PowerWash':r'relax|co-?op|repetit|ding|zen',
'Car Mechanic':r'repetit|realis|tedious|bug',
'Pumping':r'no replay|bug|active|performance|customi',
'Barn Finders':r'save|repetit|bug|bidding',
'Arcade Paradise':r'DLC|mini-?games|pacing|music|soundtrack',
'Roadhouse':r'short|story|custom|bug',
'Food Truck':r'abandon|hand holding|bug|music',
'The Last Gas':r'grind|story|co-?op|repetit',
'Supermarket Together':r'free|save|troll|price'}
for sec in secs[1:]:
    name=sec.split('\n',1)[0]
    k=[v for n,v in q.items() if name.startswith(n)]
    if not k: continue
    body=sec.split('\n',1)[1]
    print('#####',name)
    c={'POS':0,'NEG':0}
    for r in re.split(r'\n(?=(?:POS|NEG) \d+ helpful)',body):
        r=re.sub(r'\s+',' ',r)
        kd=r[:3]
        if kd not in c or c[kd]>=2: continue
        m=re.search(k[0],r[30:],re.I)
        if m:
            a=30+m.start()
            print(kd,'|',r[max(0,a-110):a+200]); c[kd]+=1
