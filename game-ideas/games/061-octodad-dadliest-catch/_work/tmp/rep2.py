import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in R if str(r.get('n','')).startswith('N')]
print(len(neg), {k:neg[0][k] for k in neg[0] if k!='text'})
key=[k for k in neg[0] if 'hour' in k or 'play' in k or k=='h']
print(key)
mouse=re.compile(r'mouse|keyboard|souris|clavier|maus|tastatur|мыш|клав|鼠|键盘|鍵|キーボ|マウス|마우스|키보드|rat[oó]n|teclado|mysz|klawiat|tastiera',re.I)
pad=re.compile(r'controller|gamepad|game pad|joystick|manette|手柄|геймпад|джой|mando|패드|コント|パッド|xbox|joypad',re.I)
for k in key:
    a=[r for r in neg if r.get(k) is not None and float(r[k])<1.0]
    w=[r for r in a if r.get('text','').strip()]
    print(k,len(a),len(w),'mouse',len([r for r in w if mouse.search(r['text'])]),'pad',len([r for r in w if pad.search(r['text'])]))
    for r in w:
        m=mouse.search(r['text'])
        if m: print('  ',r['n'],r[k],r['text'][max(0,m.start()-80):m.end()+80].replace('\n',' '))
