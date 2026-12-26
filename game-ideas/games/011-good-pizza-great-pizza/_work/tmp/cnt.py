import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in R if r['n'].startswith('N')]
pats={
 'save':r'save ?(file|data|game)|saves?\b|progress|reset|wiped|cloud|corrupt|存档|進度|进度|存檔|сохран|прогресс|guardad|partida|sauvegard|kayıt|저장|세이브|セーブ|データ|zapis|salvar|salvament',
 'click':r'click|wrist|arthrit|carpal|hand(s)? (hurt|ache|pain)|drag(ging)?\b|hold(ing)? (the )?(mouse|button)|one (by|at a) (one|time)|repetitive strain|点击|點擊|鼠标|滑鼠|手(酸|痛|疼)|клик|мыш|clic|ratón|souris|tıkla|클릭|마우스|クリック|マウス|klik|mysz',
}
for k,p in pats.items():
    hit=[r for r in neg if re.search(p,r.get('text',''),re.I)]
    print(k,len(neg),len(hit))
    for r in hit[::max(1,len(hit)//14)][:14]:
        t=re.sub(r'\s+',' ',r['text'])
        m=re.search(p,t,re.I)
        a=max(0,m.start()-70)
        print('  ',r['n'],t[a:a+170])
