import json,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/099-the-witness/_work/reviews/raw.jsonl')]
T=['laser|激光|レーザー|лазер|光束|레이저','desert|沙漠|砂漠|пустын|désert|Wüste|사막','swamp|marsh|bog|沼泽|湿地|沼地|болот|marais|Sumpf|늪','treehouse|tree house|树屋|ツリーハウス|дерев.. на дерев|트리하우스','quarry|采石|採石|карьер|carrière|Steinbruch|채석','keep\\b|castle|城堡|замок|замк|château|Burg|성\\b','monastery|temple|神庙|宗庙|寺|монастыр|храм|temple','jungle|bamboo|丛林|竹林|ジャングル|джунгл|bambou|대나무','bunker|greenhouse|温室|теплиц|бункер|serre|온실','town|village|小镇|村|город|ville|Stadt|마을','windmill|theat|cinema|风车|影院|電影|映画|мельниц|кинотеатр|moulin|Mühle|풍차','symmetry|对称|対称|симметр|symétrie','glass ?factory|玻璃|glasfabrik|стекольн','orchard|apple|苹果|リンゴ|яблок|pomme','shady|maple|枫叶|影|тен[ьи]|ombre','mountain|雪山|山顶|山内|гор[аеуы]|montagne|Berg|산 ','cave|cavern|地下|洞|пещер|洞窟|Höhle','challenge|限时|留声机|音乐盒|record player|gramoph|граммофон|челлендж|チャレンジ|챌린지','obelisk|方尖碑|黑曜石|オベリスク|обелиск|obélisque|石柱','boat|小船|ボート|лодк|bateau|Boot|배를','statue|雕像|石像|стату|скульпт','shipwreck|沉船|難破|кораб|épave','hotel|酒店|ホテル|отел|hôtel','ending|结局|結局|エンディング|концовк|fin secr|엔딩','tetris|俄罗斯方块|テトリス|тетрис|테트리스','star|八角星|星|звезд','hexagon|六边|六角|шестиуг','triangle|三角|треуголь','elevator|电梯|エレベータ|лифт|ascenseur|엘리베이터','eclipse|月|moon|затмен','tarkovsk|nostalg|feynman|burke|塔可夫|费曼|Тарковск|Фейнман','psalm|诗篇|詩篇|псал','audio ?log|recording|录音|録音|аудио|enregistr','colou?rblind|色盲|色弱|дальтон','invert|fov|视野|視野角','save|存档|セーブ|сохран','erase|消除|叉|Y形|cancel','pillar|column|柱|колонн|pilier']
S=[]
for d in R:
    t=d['text']; s=[i for i,p in enumerate(T) if re.search(p,t,re.I)]
    S.append((len(s),len(t),d['n'],d['language']))
S.sort(key=lambda x:(-x[0],x[1]))
c=0
for i,x in enumerate(S[:140]):
    c+=x[1]
    print(x,c,end=' | ' if i%3 else '\n')
print('\n==')
D={d['n']:d for d in R}
done=set('P661 P735 P852 P797 P856 P842 P676 P703 P716 P752 P760 N228 N235 N346 N401 N405 N475 N643 N732 N921 N923 N934 N992 P54 P32 P160 P256 P403 P405 P541 P605'.split())
def w(s): return sum(1 if ord(c)>0x2e80 else .45 if ord(c)>0x400 else .27 for c in s)
buf=[];cw=0;k=1
def flush():
    global buf,cw,k
    if buf: open(f'/home/claude/gmwork/games/099-the-witness/_work/tmp/r{k:02d}.txt','w').write('\n\n'.join(buf)); print(k,int(cw),len(buf)); k+=1; buf=[];cw=0
for x in S[:125]:
    if x[2] in done: continue
    d=D[x[2]]; t=f"[{d['n']} {d['date']} {d['hours_then']}h {d['language']}] "+re.sub(r'\s+',' ',d['text'])
    if cw+w(t)>19000: flush()
    buf.append(t);cw+=w(t)
flush()
