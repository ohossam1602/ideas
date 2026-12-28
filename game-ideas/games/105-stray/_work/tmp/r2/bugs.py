import json,re,sys
R={r['n']:r for r in json.load(open('all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(f): n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
X=re.compile(r"\bbugs?\b|buggy|glitch|crash|freez|stuck|softlock|fall(s|ing|en)? (through|out|infin|into|under)|fell|void|black screen|fatal|баг|глюк|вылет|застр|провал|за карт|卡死|闪退|bug|穿模|卡住|卡在|崩|虚空|掉到|弹|absturz|abgest|feh?ler|fallo|trab|trava|bogue|plant|hata|버그|튕|추락|バグ|błęd|картин|picture|painting|photo|frame on|画|照片|액자|bild|tableau|quadr|cuadr|mouse|мыш|鼠标|maus|defluxor|дефлюксор|净化|won.?t (start|launch)|not (start|launch)",re.I)
for n in sorted((n for n in C if n[0]==sys.argv[1] and n[1].isdigit() and C[n]&{'bu','cr'}),key=lambda n:int(n[1:])):
    t=re.sub(r'\s+',' ',R[n]['text']); s=[];last=-1
    if len(t)<330: s=[t]
    else:
        for m in X.finditer(t):
            if m.start()<last: continue
            s.append(t[max(0,m.start()-70):m.end()+110]); last=m.end()+110
            if len(s)>=3: break
    print(n,R[n]['date'][2:7],''.join(sorted(C[n]&{'bu','cr'})),'|'.join(s)[:560])
