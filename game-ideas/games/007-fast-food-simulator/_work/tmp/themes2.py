import json,re,sys,collections,statistics as st
sys.stdout.reconfigure(encoding="utf-8")
P="D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
rows=[r for r in rows if r.get("n")]
N=[r for r in rows if r["n"][0]=="N"]; Q=[r for r in rows if r["n"][0]=="P"]
for nm,s in (("neg",N),("pos",Q)):
    h=[r["hours_then"] for r in s if r["hours_then"] is not None]; ht=[r["hours_total"] for r in s if r["hours_total"] is not None]
    print(nm,len(s),"median hours then",st.median(h),"total",st.median(ht),"quartiles",st.quantiles(h,n=4),"under2h",sum(x<2 for x in h),"2-5",sum(2<=x<5 for x in h),"5-15",sum(5<=x<15 for x in h),"15-30",sum(15<=x<30 for x in h),">30",sum(x>=30 for x in h),">100",sum(x>=100 for x in h),"refunded",sum(bool(r["refunded"]) for r in s))
T={
"runs well / looks good":r"graphic|graphi|runs (well|great|smooth|fine)|smooth|no bugs|well optimi[sz]ed|looks (good|great|amazing|nice)|beautiful|polished|画面|畫面|그래픽|grafik|graph(isme|ique)|gráfic|график|グラフィック",
"family / kids / partner":r"daughter|\bson\b|\bkids?\b|children|wife|husband|girlfriend|boyfriend|family|partner|Kinder|Tochter|Sohn|Freundin|\bfille\b|\bfils\b|famille|hija|hijo|familia|filha|filho|família|namorad|жен[аоы]|дочь|дочк|сын|семь|kızım|oğlum|女朋友|老婆|女儿|女兒|儿子|아들|딸|와이프|여자친구|남편|家族|妻|娘|息子",
"prologue / demo":r"prologue|demo\b|试玩|試玩|序章|체험판|데모|体験版|プロローグ|пролог|демо",
"devs came back / supportive":r"(finally|they) (came|are|re) back|came back|not dead|isn.?t dead|dev(eloper)?s? (listen|care|are (still )?(work|active|great|good))|keep it up|support the dev|回来了|回來了|复活|復活|돌아왔",
"on sale ok":r"on sale|wait for (a )?sale|discount|打折|特价|特價|할인|im (sale|angebot)|en promo|en solde|en oferta|promoção|по скидке|indirim|セール",
"early potential":r"potential|potenti|potencia|потенциал|潜力|潛力|잠재|potansiyel|ポテンシャル",
"drive-thru":r"drive.?thr|drive.?in|得来速|得來速|车道|드라이브|ドライブスルー|автораз",
"streamer":r"streamer|youtube|twitch|caseoh|neebs|主播|유튜브|스트리머|配信|実況|ютуб|стрим",
"voice/shout":r"yell|scream|shout|cr(y|ie|ier)|schrei|brüll|吼|骂|叫|소리|怒号|орать|орём|кричат|bağır|grit",
"communication ban discord":r"discord",
"open world":r"open.?world|offene welt|monde ouvert|mundo (abierto|aberto)|открыт\w+ мир|开放世界|開放世界|오픈월드|açık dünya|オープンワールド",
"unlock beyond / max level":r"max(ed)? level|level (30|cap)|max level|cap(ped)?\b|满级|滿級|30级|30級|만렙|niveau max|nivel máx|nível máx|макс\w* уров",
"controller/deck":r"controller|gamepad|steam ?deck|手柄|컨트롤러|manette|mando|controle|геймпад|コントローラ",
"cleaning":r"\bclean(ing)?\b|打扫|打掃|清洁|清潔|청소|putzen|sauber|nettoy|limpi|limpe|убор|убир|temizl|掃除",
"hate realistic":r"asset (flip|pack|store)|fab\.com|unreal (asset|kit)",
}
for k,p in T.items():
    rx=re.compile(p,re.I|re.S)
    n=[r for r in N if rx.search(r["text"])]; q=[r for r in Q if rx.search(r["text"])]
    print(f"{k:32s} N {len(n):4d} ({len(n)/10.32:4.1f}%)  P {len(q):4d} ({len(q)/9.99:4.1f}%)",[(r['n'],r['helpful']) for r in sorted(q,key=lambda r:-r['helpful'])[:5]])
