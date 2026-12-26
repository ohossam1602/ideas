import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
P=[r for r in R if r['kind']=='positive' and r.get('text')]
rx=re.compile(r"aged|ag(e)?ing|age(s|d)? (well|great|good)|holds? (up|out)|held up|test of time|timeless|even (today|now)|to this day|still (holds|great|good|scary|amazing|one of|the best|a |an |terrif|hits|works|looks|gets|manages|so )|years? (later|old|ago|after)|after (all these|so many|ten|10|\d+) ?years|decade|old but|for (its|it's) (age|time)|in 20(19|2\d)|сих пор|сей день|даже (сейчас|сегодня|спустя)|спустя|устаре|актуальн|и сейчас|и по сей|до сих|досі|至今|依然|仍然|现在(玩|看|也|依)|过时|十年|多年|经典|経った|今でも|今もなお|色褪|古さ|아직도|지금(도|봐도|해도)|년 ?(이 )?지|hala|hâlâ|yıl(lar)? (sonra|geçmiş)|eskimemiş|güncel|aún|todavía|sigue siendo|envejec|hoy en día|ainda (é|assim|hoje|continua|assusta)|até hoje|envelhec|anos depois|immer noch|heute noch|nach all den Jahren|gealtert|encore (aujourd|maintenant)|vieilli|toujours aussi|nadal|wciąż|po latach|zestarz|invecchiat|ancora oggi",re.I)
H=[]
for r in P:
    m=rx.search(r['text'])
    if m: H.append((r,m))
print(len(H),'candidates of',len(P))
with open('../tmp/cand_age.txt','w',encoding='utf-8') as f:
    for r,m in H:
        s=max(0,m.start()-70)
        f.write(f"{r['n']} {r['date'][:7]} {r['language'][:3]} :: {r['text'][s:m.end()+70]}".replace('\n',' ')+"\n")
