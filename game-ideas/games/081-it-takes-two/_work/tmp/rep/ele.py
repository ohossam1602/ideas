import json,re
B='/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl'
rows=[r for r in (json.loads(l) for l in open(B,encoding='utf-8')) if r.get('n')]
pat=re.compile(r"elephant|elefant|éléphant|фан[тт]|слон|\bслон|Лапк|小象|大象|公主象|象女王|小可爱|小可愛|cutie|큐티|코끼리|ゾウ|象さん|ぬいぐるみ|キューティ|słoni|elefánt|\bfil\b|\bfili|\bfile\b|fil kraliçe|Fanti|elefanta|Elly|Элли|heffalump|象",re.I)
wide=re.compile(r"elephant|elefant|éléphant|слон|象|cutie|큐티|코끼리|ゾウ|\bfil(i|in|e)?\b|słoni",re.I)
fp=re.compile(r"对象|對象|印象|想象|想像|国际象棋|象棋|现象|現象|抽象|形象|景象|迹象|具象|气象|万象")
exact=re.compile(r"elephant|elefant|éléphant|слон|Лапк|cutie|큐티|코끼리|ゾウ|キューティ|słoni|\bfil(i|in|e|e?)\b|Fanti|heffalump",re.I)
for kind in('positive','negative'):
    R=[r for r in rows if r['kind']==kind]

    w=[r['n'] for r in R if wide.search(r['text'])]
    ok=[]; bad=[]
    for r in R:
        t=r['text']; t2=fp.sub('',t)
        if exact.search(t2) or '象' in t2 or '小可爱' in t2 and False: ok.append(r['n'])
        elif r['n'] in w: bad.append(r['n'])
    print(kind,len(R),'wide',len(w),'real',len(ok),'false',len(bad)); print(' '.join(bad)); 
    if kind=='positive': print(' '.join(ok))
