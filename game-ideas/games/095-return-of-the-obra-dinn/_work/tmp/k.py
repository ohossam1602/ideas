import re,glob
txt=''.join(open(f,encoding='utf-8').read()+'\n' for f in sorted(glob.glob('full/*.txt')))
txt=re.sub(r'(?<!\n)\n(?!\[)','',txt); d={}
for r in re.split(r'\n(?=\[[NP]\d+\|)',txt):
    m=re.match(r'\s*\[([NP]\d+)\|',r)
    if m: d[m.group(1)]=r
T='''N176 storm|leave
P167 13
N562 100|blank
N672 four corpses
P265 7:20|7시|시계|바늘
P946 watch
N223 diamond|blur
N627 triangle
N738 arrow|hammock
N300 difficult|elimination
P43 Pfeife|Tabak
P56 trois|lignes|sexe|genre
N147 bookmark
N398 bookmark
P90 폭풍
N345 船員|ロシア
N332 four|drown
P453 overboard
P510 大提琴
N949 only need 2|firing|execution
P518 usually
N878 purser|Purser
P290 波斯|弯刀|签名
P334 子弹
P428 x
N358 wedding|ring
P393 戒指
N225 x
P225 ハンモック|寝床
P651 吊床
N955 hammock
P467 shoe
P531 鞋
P533 x
N424 雨
P577 дві|два|двох|59|58
P893 回退
N394 rewind
N571 peephole
P601 fessura|feritoia|spioncino|buco
P557 creak
N519 preface|chapter
N884 storm
P808 x
P60 tutorial
N248 튜토리얼|클릭
N56 5 sec|second
N53 Sluggish|sensitiv
P435 deck
P433 Switch
P536 Switch
P177 PS4|PlayStation
P14 controller|gamepad
P370 Controller|Gamepad
N182 vsync|tearing
N839 tear
P833 яркост|яркость
P712 ultrawide|ultra
P450 60
N808 이름|유저|한글
N407 lost|7
N942 save
N762 partida|guardad|borr
N243 save|erase
N657 存档
P214 chair|sedia|стул|sill|кресл
N304 bookmark
P984 补丁|模组|mod
P998 mod|补丁
N855 PROTON
P42 x'''
for l in T.split('\n'):
    i,k=l.split(' ',1)
    r=d.get(i,'')
    m=list(re.finditer(k,r,re.I))
    print(i,'|',k,'|',' … '.join(r[max(0,x.start()-60):x.end()+110] for x in m[:2]) if m else 'NO MATCH: '+r[:160])
