import json,re,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
rows=[r for r in rows if re.match(r'[NP]\d+$',r.get('n','')) and r['kind']=='positive']
A={
'build':r'build|\bbau|gebaut|строи|постро|建|盖房|building|건축|건설|짓|inşa|ev yap|constru|b[aâ]ti|budow|stav[eě]|[eé]p[ií]t',
'decor':r'furni|decorat|interior|design|m[oö]bel|einricht|dekor|gestalt|мебел|декор|интерьер|дизайн|家具|装修|裝修|装饰|内装|インテリア|가구|인테리어|꾸미|mobilya|dekoras|decora|mueble|m[oó]ve(is|l)|d[eé]cor|meuble|am[eé]nag|mebl|wystr|urz[aą]dz|n[aá]bytk|zaři[zž]',
'drive':r'driv(e|ing)|\bcars?\b|vehicle|taxi|\bauto|fahr|машин|ездит|такси|开车|開車|车|車|運転|운전|택시|araba|ara[cç]|s[uü]rme|taksi|conduc|coche|carro|dirig|voiture|conduire|samoch|jazd|je[zź]dz|ř[ií]d',
'clean':r'recycl|trash|garbage|rubbish|demoli|sledge|destroy|\bclean|m[uü]ll|abri[sß]|putz|renov|мусор|ломать|снос|убира|уборк|ремонт|垃圾|拆|回收|清洁|打扫|翻新|ゴミ|リサイクル|解体|掃除|쓰레기|재활용|철거|청소|[cç][oö]p|geri d[oö]n|y[iı]k(ma|ı)|temizl|basura|recicl|demol|limp|lixo|d[eé]chet|d[eé]mol|nettoy|[sś]mieci|recykl|wyburz|sprz[aą]t|odpad|úklid|reforma|remont',
'deliver':r'deliver|logistic|cargo|parcel|\bliefer|logistik|paket|достав|груз|посыл|快递|物流|送货|运输|配達|物流|配送|배달|택배|kargo|lojistik|teslim|entrega|log[ií]stic|livrais|livr|dostaw|logisty|dodáv|rozvoz',
'company':r'company|business|employ|\bfirma|unternehmen|компани|бизнес|公司|会社|회사|şirket|empresa|entreprise|firm[eęay]\b',
'nature':r'plant(ing)? trees|\btrees?\b|go green|river|\beco|wildlife|umwelt|b[aä]ume|дерев|эколог|种树|植树|环保|植林|環境|나무|환경|a[gğ]a[cç]|[cç]evre|[aá]rbol|[aá]rvore|arbre|[eé]colog|drzew|ekolog|strom',
'other':r'fishing|fisch|рыбал|钓鱼|釣り|낚시|bal[iı]k|pesca|p[eê]che|w[eę]dk|ryb|storage auction|auction|rent',
}
cnt=collections.Counter(); ex=[]
W=re.compile(r'variety|so much to do|lots? to do|plenty to do|many things to do|much more to do|more (stuff|things) to do|so many things|different (things|jobs|tasks|types|activities)|all in one|rolled into one|abwechsl|vielf[aä]lt|vielseit|viel zu tun|разнообраз|много (чего|всего|дел)|разные (задан|виды|работ)|多样|多樣|丰富|豐富|各种|各種|いろいろ|色々|様々|やることが|やれること|できることが|다양|할 ?(게|것|거) ?많|çeşit|bir ?çok (şey|i[sş])|yap[iı]lacak|variedad|variad|variedade|vari[eé]t|muchas cosas|muitas coisas|plein de choses|beaucoup de choses|r[oó][zż]norod|du[zż]o (rzeczy|mo[zż]liwo)|spoust|rozmanit',re.I)
n3=n4=w=both=0
for r in rows:
    k=sum(1 for p in A.values() if re.search(p,r['text'],re.I))
    cnt[k]+=1
    h=bool(W.search(r['text']))
    n3+=k>=3; n4+=k>=4; w+=h; both+=(k>=4 or h)
print(sorted(cnt.items())); print('>=3 kinds',n3,'>=4 kinds',n4,'variety words',w,'either(>=4 or words)',both)
