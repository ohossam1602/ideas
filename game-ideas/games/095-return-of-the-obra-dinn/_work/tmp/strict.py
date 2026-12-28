import re,random,sys
exec(open('/home/user/gmwork/games/095-return-of-the-obra-dinn/_work/tmp/samp.py',encoding='utf-8').read().split("w=int(sys.argv[1])")[0])
S={
'price':r'\bprice|pricey|expensive|overpriced|\$ ?\d|\d ?(\$|€|£|dollars|euros|usd|gbp)\b|\d ?[€£$]|on sale\b|\bdiscount|价格|價格|原价|原價|打折|史低|折扣|特价|(?<![а-яё])цен[аыуеойм]\w{0,2}\b(?!т)|скидк|распродаж|\bprix\b|\bpreis|\bprecio|\bpreço|가격|세일|할인|\bfiyat|\bcenę\b|\bceny\b|\bprezzo|値段|セール|価格|\bsaldi\b|\bpromoç',
'eyes sore':r'eye.?strain|(hurt|strain|hard|rough|tir|tax|sore|harsh|kill|pain|burn|bleed|fatigu|bother|tough|rest)\w{0,4}.{0,25}\beyes?\b|\beyes? (hurt|ache|strain|fatigue|bleed|tired|sore|were|are (hurt|tired))|headache|migraine|眼睛.{0,12}(痛|疼|累|难受|難受|瞎|花|酸|受不了|疲)|(伤|傷|费|刺|辣|累|晃|闪瞎|瞎).{0,2}眼|眼瞎|目が(疲|痛|つか|チカ)|目に(悪|優しくな)|глаз\w{0,3}.{0,25}(устал|устаю|бол|вытек|режет|слез)|(устал|устаю|бол|вытек|режет|выжиг|вырвиглаз)\w{0,4}.{0,20}глаз|вырвиглаз|голов\w{0,3}.{0,12}бол|mal (aux|de) (yeux|tête)|(dolor|cansa|duel)\w{0,4}.{0,25}(ojos|cabeza)|(dor|cansa|dói)\w{0,4}.{0,25}(olhos|cabeça)|augen.{0,20}(weh|schmerz|anstreng|müde)|kopfschmerz|눈이.{0,8}(아|피|침|빠)|눈 ?(아|피|뽕)|두통|göz.{0,15}(yor|ağr|acı)|baş ağrı|(bol|męcz)\w{0,4}.{0,15}oczy|oczy.{0,15}(bol|męcz)|mal di testa|occhi.{0,15}(stanc|male)',
'maker':r'Lucas Pope|\bPope\b|卢卡斯|卢卡|盧卡斯|Поуп|Поуп|ルーカス|루카스|one[- ]man\b|solo.?dev|single.?hand|\b(by|from) (just |only )?(one|a single) (man|person|guy|dude|dev|developer)|one (man|person|guy|dude) (made|develop|creat|did|team|fulfil)|single (developer|person)|一个人(就)?(制作|开发|完成|做|独立)|一人(制作|独立|完成|开发)|独自|(один|одним|одного) (человек|разработчик)|1인 ?(개발|제작)|혼자|一人で(作|制作|開発)|une seule personne|une personne|un solo|um[a]? (só|única) pessoa|einem (einzigen|mann)|jedn(a|ą|ej) osob|tek (kişi|başına)|una sola persona',
'sick':r'motion.?sick|nauseous|nauseat|\bnausea\b|\bdizz|vertigo|vomit|(sea|simulation|3d).?sick|(feel|felt|feeling|get|got|me).{0,10}\bsick\b|晕 ?3|3d ?(眩)?晕|3d ?(眩)?暈|3d.{0,4}眩晕|暈 ?3|头晕|頭暈|眩晕|暈眩|晕(得|的)|晕船|晕上加晕|(好|很|太|会|有点|越玩越|不行.{0,4}|真)晕|防晕|укачи|тошнот|тошнит|стошн|mal de mer|nausée|mareo|mare(a|é|ado)\b|enjoo|enjoad|멀미|어지러|어지럽|酔|übelkeit|\bübel\b|mdłoś|mide bul|mal di mare|nausea',
'forget':L['D wish to forget and play again'],
}
w=int(sys.argv[1]);nb=int(sys.argv[2]);ng=int(sys.argv[3])
for k in sys.argv[4:]:
    c=re.compile(S[k],re.I|re.S)
    for s,n in (('N',nb),('P',ng)):
        h=[(a,t) for a,t in R if a[0]==s and c.search(t)]
        random.seed(7);smp=h if n>=len(h) else random.sample(h,n)
        smp.sort(key=lambda x:int(x[0][1:]))
        print(f'=== {k} {s}: {len(h)} hits, {len(smp)} shown')
        for a,t in smp:
            m=c.search(t);print(a,'|',t[max(0,m.start()-w):m.end()+w])
