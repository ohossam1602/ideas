import json,re,sys
R={d['n']:d for d in (json.loads(l) for l in open('D:/Omar Games/games/013-bakery-simulator/_work/reviews/raw.jsonl',encoding='utf-8')) if d['n']}
mx=re.compile(r'machine|automat|former|shaper|机器|機器|自动|自動|機械|기계|자동|машин|автомат|maschin|máquina|maquina|maszyn|makine|otomat|macchin',re.I)
for i in sys.argv[1:]:
    t=' '.join(R[i]['text'].split())
    ms=list(mx.finditer(t))
    out=[]; last=-1
    for m in ms:
        s=max(0,m.start()-90); e=min(len(t),m.end()+90)
        if s<=last: out[-1]=out[-1][:]+t[last:e]; last=e; continue
        out.append(t[s:e]); last=e
    print(i,'('+str(len(t))+' chars)',':: '+' | '.join(out)[:700] if out else ':: (no machine word)')
