import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'физик|物理|f[ií]sica|physik|physique|fizy|fizik|물리|бросить|кидать|швыр|толкать|опрокину|tirar (objetos|cosas)|empujar|werfen|umwerfen|丢东西|扔|推倒|던지',re.I)
for r in R:
    n=r.get('n','')
    if not n: continue
    t=r['text'].replace('\n',' ')
    m=rx.search(t)
    if m: print(n,r['language'][:3],'|',t[max(0,m.start()-60):m.end()+60])
