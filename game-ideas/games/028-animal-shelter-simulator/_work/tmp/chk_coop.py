import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
p=re.compile(r'co-?op|multi-?player|with (my |your )?friends|play.{0,15}together|кооп|мультипле|联机|連機|多人|合作|멀티|협동|マルチ|協力プレイ|multijugador|multiplayer|coopérat|multijoueur|mehrspieler|zu zweit|zusammen spielen|współ|multi oyun|arkadaşlarla|cooperativ',re.I)
for k in ['positive','negative']:
    h=[d['n'] for d in rv if d['kind']==k and p.search(d['text'])]
    print(k,len(h))
