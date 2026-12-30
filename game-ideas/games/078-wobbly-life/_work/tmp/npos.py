import json,re
R=[json.loads(l) for l in open('/home/user/gmwork/games/078-wobbly-life/_work/reviews/raw.jsonl',encoding='utf8')]
N=[d for d in R if d['n'].startswith('N')]
T={
'look':r"cute|adorable|graphi|grafi|colou?rful|art style|charming|süß|cartoon|可爱|画风|mignon",
'good idea/fun':r"fun game|good game|great game|love (the|this) game|cute game|cool game|nice game|gutes spiel|buen juego|jogo (é )?(bom|legal)|хорошая игра|игра хорош|好玩|不错",
'secrets':r"secret|hidden|explor|discover|geheim|探索|彩蛋|секрет",
'laugh':r"laugh|hilari|funny|lustig|witzig|搞笑|смешн|stitches",
'clothes':r"cloth|outfit|costume|customi",
'music':r"music|musik|音乐|музык",
}
for k,rx in T.items():
    h=[d for d in N if re.search(rx,d['text'],re.I)]
    print('==',len(h),k)
    for d in h:
        m=re.search(rx,d['text'],re.I); s=max(0,m.start()-45)
        print(d['n'],d['text'][s:m.end()+55].replace('\n',' '))
