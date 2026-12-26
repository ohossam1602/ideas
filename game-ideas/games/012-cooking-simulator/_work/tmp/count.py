import sys, json, re
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
PATS={
 'lonely_people': r'lonely|loneliness|feels? (very |so |a bit )?alone|all alone|by yourself|no (other )?(chefs?|staff|people|npcs?|customers?|guests?|waiters?|coworkers?)\b|(never|don.?t|can.?t|cannot) (even )?(get to )?see (the |your |any )?(customers?|guests?|restaurant)|faceless|孤独|寂寞|孤单|看不到(客人|顾客)|看不见(客人|顾客)|一个人的厨房|одиноко|одиночеств|einsam|yalnız hissed|solitari|sozinh|외로|寂し|g[aä]ste.{0,20}(nicht sehen|nie)',
 'relax_mode': r'relax(ed|ing)? mode|chill(ed)? mode|zen mode|peaceful mode|peace mode|放松模式|休闲模式|轻松模式|悠闲模式|режим.{0,12}(релакс|расслаб|отдых)|entspann\w*.?modus|rahat mod|modo (relax|tranquil)|릴랙스|リラックスモード',
 'prep': r'\bprepp?(ing|ed)?\b|\bprep\b|mise en place|备料|备菜|预制|заготов|vorbereit|ön hazırlık|下ごしらえ|仕込み',
 'tutorial': r'tutorial|cooking school|教程|教学|新手指引|обучени|туториал|öğretici|튜토리얼|チュートリアル|einführung|tutoriel',
 'money_no_use': r'money.{0,60}(nothing|useless|pointless|no use|meaningless|don.t need)|nothing (else )?to (buy|spend)|(no|nothing).{0,15}spend (your |the )?money|钱.{0,12}(没用|没处|没地方|花不)|деньг\w*.{0,30}(некуда|незачем|бесполез)|para.{0,20}(harcayacak|işe yaramı)',
 'translation': r'translat|localisation|localization|перевод|번역|翻译|汉化|翻訳|übersetz|çeviri|tradu',
 'compare': r'overcooked|plate ?up|cook,? serve|surgeon sim|job sim|chef life|bakery sim|food truck|kebab chef|cooking mama|gas station sim|house flipper|powerwash|chef: a|pizza maker',
}
def run(name, show=0, kind=None, ctx=70):
    rx=re.compile(PATS[name], re.I|re.S)
    hits={'N':[],'P':[]}
    for r in rows:
        t=r['text']; m=rx.search(t)
        if m: hits[r['n'][0]].append((r,m))
    print(f"== {name}: negative {len(hits['N'])}, positive {len(hits['P'])}")
    if show:
        for k in (kind or 'NP'):
            for r,m in hits[k][:show]:
                t=r['text']; a=max(0,m.start()-ctx); b=min(len(t),m.end()+ctx)
                print(f"{r['n']}|{t[a:b]}".replace('\n',' '))
if len(sys.argv)>1:
    run(sys.argv[1], int(sys.argv[2]) if len(sys.argv)>2 else 0, sys.argv[3] if len(sys.argv)>3 else None, int(sys.argv[4]) if len(sys.argv)>4 else 70)
else:
    for k in PATS: run(k)
