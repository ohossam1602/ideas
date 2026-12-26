import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rs=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[d for d in rs if d['kind']=='negative']; pos=[d for d in rs if d['kind']=='positive']
def run(label,pats,lst,show=0):
    r=re.compile(pats,re.I); h=[d for d in lst if r.search(d['text'])]; print(label,len(h))
    for d in h[:show]: m=r.search(d['text']); print('  ',d['n'],re.sub(r'\s+',' ',d['text'][max(0,m.start()-50):m.end()+50]))
price=r"worth|price|\$ ?\d|\d ?\$|dollar|euro|expensive|overpriced|refund|money|деньг|руб|preço|dinheiro|precio|dinero|para |lira|zł|Geld|prix|钱|원 "
run('neg price talk',price,neg)
run('pos price talk',price,pos)
run('neg overrated/youtube',r"overrated|over-rated|overhyped|hype|youtube|youtuber|ютуб|переоцен|abartılmış|sobrevalorad|superestimad|überbewertet|过誉|과대|surcoté|markiplier|pewdiepie",neg)
run('neg boring/repetitive',r"boring|bored|repetit|repeti|same (thing|every)|tedious|monoton|однообраз|скучн|sıkıcı|chato|enjoad|aburrid|repetitiv|langweilig|nud(n|a)|无聊|单调|지루|반복",neg)
run('neg scare wears off / jumpscares',r"jump ?scare|jumpscare|scare wears|not scary|isn.?t scary|cheap scare|predictable|wears off|скример|не страшн|susto|korkutucu değil|吓|점프",neg)
run('pos atmosphere/sound',r"atmosph|sound|audio|ambien|атмосфер|звук|atmosf|ses |som |sonido|ambiente|Klang|dźwięk|氛围|音|분위기|소리|ambiance",pos)
run('pos story/lore',r"lore|story|theor|secret|mystery|сюжет|истори|лор|hikaye|história|historia|trama|Geschichte|fabuła|剧情|故事|스토리|histoire",pos)
