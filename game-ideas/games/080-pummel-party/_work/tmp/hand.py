import re,sys
sys.path.insert(0,'/home/claude/gmwork/games/080-pummel-party/_work/tmp')
from counts import L,T
T2={
'items':r"rocket|boxing glove|shotgun|\bbees\b|beehive|giga laser|火箭|拳套|散弹|霰弹|蜂|ракет|перчатк|rakete|boxhandschuh|cohete|foguete|luva|giant laser|激光炮|weapons? (are|is)|items? (are|is)",
'action':r"violen|blood|gore|brutal|血腥|暴力|кров|blut|sangr|weapons|kill (your|my|each)|murder",
'better':r"better than mario|mario party (but|on pc|for pc|for adults|killer|on steroids)|(best|closest).{0,40}mario|比马.{0,8}(好|强)|besser(e|es)? (als )?mario|mejor que (el )?mario|melhor que (o )?mario|лучше.{0,14}марио",
'updates':r"\bupdat|developer|\bdevs?\b|更新|обновл|разраб|entwickler|desarrollador|desenvolved|güncelle|yapımcı",
'easy':r"easy to (learn|pick|play|understand|get)|simple (to|rules|controls)|上手|leicht zu|einfach zu|fácil (de|para)|прост(ая|ые|о|ой) |basit|kolay|casual|简单",
'look':r"graphic|art ?style|visual|画面|画风|美术|график|grafik|gráfic|cute|stylized|cartoon",
'family':r"\bfamil(y|ie|ia)\b|\bkids\b|children|\bson\b|daughter|wife|girlfriend|女朋友|室友|宿舍|kinder|семь[яёе]|hijos|filhos|couch|split.?screen|sofa|local(ly)?|本地",
'boards':r"\b(boards|maps)\b|地图|карт[аы]|karten\b|mapas|haritalar",
'evening':r"hours|часов|часа|小时|stunden|horas|saat(ler|lerce)|evening|night|abend|noche|noite|вечер",
}
if __name__=='__main__':
    TT={**T,**T2}
    for a in sys.argv[1:]:
        k,side=a.split(':');R=re.compile(TT[k],re.I)
        h=[(r['n'],r['text'].replace('\n',' '),R.search(r['text'])) for r in L if r['n'][0]==side]
        h=[x for x in h if x[2]];print('##',a,len(h))
        for n,t,m in h: print(n,t[max(0,m.start()-30):m.end()+38])
