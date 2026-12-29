import json,re
R=[json.loads(l) for l in open('/home/user/gmwork/games/091-grounded/_work/reviews/raw.jsonl')]
P={'friend':r'friend|друз|друг|朋友|freund|\bami|amig|arkada|przyjac|친구|友達|フレンド|kumpel|друж',
'explore':r'explor|исслед|探索|erkund|entdeck|keşf|탐험|探検|odkryw|досл',
'sale':r'\bsale\b|discount|скидк|折|打折|特价|史低|promo[cçt]|rebaja|descuento|sconto|angebot|indirim|セール|할인|zniżk|en solde|знижк|przecen',
'guide':r'\bwiki|guide|гайд|攻略|guía|tutorials? (on|from)|google|youtube',
'lag':r'\blag|desync|disconnect|rubberband|лаг|рассинхрон|вылет|掉线|延迟|延遲|卡顿|断线|verbindung|connection|соедин|联机|連線|联网',
'build':r'build|\bbase|строи|баз|建|bauen|basis|constru|bâti|inşa|건설|建築|budow'}
for k,p in P.items():
    g=[r['n'] for r in R if r['n'].startswith('P') and re.search(p,r['text'],re.I)]
    b=[r['n'] for r in R if r['n'].startswith('N') and re.search(p,r['text'],re.I)]
    print(k,'good',len(g),'bad',len(b)); 
    if k in('guide','sale'): print(' '.join(g))
