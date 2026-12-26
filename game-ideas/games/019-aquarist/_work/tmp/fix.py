import json,re
rows=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
T={
'relax':r'relax|chill(?!u)|\bcozy\b|\bcosy\b|\bcalm|peaceful|\bzen\b|soothing|unwind|therap|entspann|ruhig|détent|détend|detent|reposant|relaj|tranquil|relassa|rilass|odpręż|spokojn|relaks|расслаб|релакс|спокой|放松|休闲|解压|解壓|放鬆|休閒|療癒|癒|のんびり|힐링|rahatla|sakin|kafa dağıt|nyugis|nyugodt|kikapcsol(ód)|hygge|rustgev|oddychov|pohod',
'learn':r'educat|\blearn|\bteach|\blern|apprend|instruct|aprend|учить|обуч|учит(?!ыв)|学习|学到|学ぶ|배우|öğren|\buczy',
'realism':r'realis(?!ed)|réalis|реалист|真实|擬真|(?<!ュート)リアル|현실|gerçekç|unrealistic|accurate',
'addict':r'addict|(?<!e)sücht|(?<!be)sucht|adicti|\bvici|зат[яи]г|залип|hooked|上瘾|上癮|lose track|lost track|time fl|zeit vergeht|bağıml|sardı|sarıyor|wciąga',
'dad':r'\bdad\b|father|vater|\bpapa\b|\bpère|padre|\bpai\b|ojciec|\btata\b|отец|\bпапа|爸|父|아빠|\bbaba',
'bugs':r'\bbugs?\b|buggy|glitch|\bcrash|freez(?!er)|(?<!recht schreib)\bfehler|absturz|\bplant(e|é)\b|błęd|баг|вылет|bug|闪退|卡死|崩|バグ|버그|\bhata|donma|\bdond(?!e)|çök',
'multi':r'multiplayer|\bco-?op\b|mehrspieler|multijoueur|联机|多人|マルチ|멀티|çok oyunculu|play(ing)? together|with (a |my )?friends?',
}
for t,p in T.items():
    rx=re.compile(p,re.I)
    out={}
    for kind in 'np':
        ids=[]
        for r in rows:
            if r['kind'][:1]!=kind: continue
            tx=(r.get('text') or '').lower()
            if len(tx)>=3 and rx.search(tx): ids.append(kind.upper()+str(r['n']).lstrip('PN'))
        out[kind]=ids
    print(t,'neg',len(out['n']),'pos',len(out['p']), out['p'] if t in ('multi',) else '')
