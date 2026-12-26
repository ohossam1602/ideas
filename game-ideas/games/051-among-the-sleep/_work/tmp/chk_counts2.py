import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
R=[r for r in R if len(r['text'].strip())>0]
P=[r for r in R if r['kind']=='positive']; N=[r for r in R if r['kind']=='negative']
def show(rx,lst,label):
    c=[r for r in lst if re.search(rx,r['text'],re.I)]
    print(label,len(c),'/',len(lst))
    return c
price=r'price|expensive|overpriced|\$|€|£|worth|money|refund|cost|дорог|цен[аеуы]\b|стоит|рубл|价|贵|块|钱|fiyat|pahal|para|caro|preço|precio|teuer|preis|geld|cher|prix|zł|cena|drog'
short=r'short|shorter|\bhours?\b|\bhrs?\b|minutes|length|коротк|корот|час[аов]*\b|минут|短|小时|分钟|kısa|saat|curt[oa]|cort[oa]|kurz|stunde|court|heure|krótk|godzin'
show(price,N,'price(neg)'); show(short,N,'short(neg)')
nf=r"not (really |very |at all |even )?(scary|frightening|creepy)|wasn'?t (really |very |at all |even )?(scary|frightening)|isn'?t (really |very |at all |even )?(scary|frightening)|no(t a)? horror|never scared|not once|no scares|не страш|страшн|不恐怖|不吓|korkutucu değil|korkmadım|não (é|da|dá) medo|não assusta|no da miedo|nicht gruselig|pas peur|nie strasz"
show(nf,N,'notscary(neg)')
show(r'boring|bored|walking sim|tedious|dull|slow|скуч|нудн|无聊|sıkıcı|chato|entedia|aburri|langweil|ennuy|nudn',N,'boring(neg)')
show(r'bug|glitch|stuck|crash|freez|fell through|fall through|баг|застр|вылет|闪退|卡住|卡死|bloque|trav(a|ou)|fehler|hata|takıl|donu',N,'bugs(neg)')
lp=r"let'?s ?play|youtube|youtuber|pewdie|markiplier|jacksepticeye|juegagerman|vegetta|kubz|yamimash|летсплей|ютуб|блогер|видео|прохожден|播主|实况|主播|up主|b站|videos? (of|about|on)|watch(ed|ing) (someone|a video|videos|people|it being)|assist(i|indo).{0,20}(vídeo|video|gameplay)|vi(a|u)? (um )?(vídeo|video|gameplay)|izledi|oglądał|regard(é|ais)"
c=show(lp,P,'letsplay(pos)')
yrs={}
for r in c: yrs[r['date'][:4]]=yrs.get(r['date'][:4],0)+1
print(sorted(yrs.items()))
hug=r'hug|обним|обня|прижать|拥抱|抱住|抱着|抱|sar[ıi]l|abraz|abraç|umarm|kuschel|knuddel|câlin|serr[ae]r|abbracc|przytul|안아|抱き'
c=show(hug,P,'hug(pos)')
show(r'read|warn|trigger|alcohol|alkohol|алкогол|酗酒|喝酒',N,'alcohol mentions(neg)')
