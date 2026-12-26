import json,re,sys
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
p=r'co-?op|multi ?player|multi-player|multijoueur|multigiocatore|wieloosobow|wspólnie|mehrspieler|zu zweit|gemeinsam|with (my )?(friends?|buddy|buddies|mates?|wife|son|daughter|kids?|husband|partner)\b|play(ing)? together|mit (einem )?freund|avec des amis|z kumplami|z przyjaci|кооп|мультипле|联机|合作|多人|マルチ|協力プレイ|multijugador|com amigos|멀티|çok oyunculu|co op|zusammen (spielen|mähen)|two.?player|2.?player|split.?screen|multiplayr|multiplaye|to play with|MP mode|online (mode|play)|a deux|à deux|2 joueurs'
m=[r for r in R if re.search(p,r['text'],re.I)]
pos=[r for r in m if r['kind']=='positive']
print('pos',len(pos),'neg',len(m)-len(pos))
for r in pos:
    t=r['text'].replace('\n',' '); k=re.search(p,t,re.I).start()
    print(r['n'], t[max(0,k-60):k+60])
