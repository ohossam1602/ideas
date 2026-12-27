import re,json,random
R=[json.loads(l) for l in open('/home/user/gmwork/games/098-superliminal/_work/reviews/raw.jsonl',encoding='utf8')]
R=[d for d in R if d.get('n')]
random.seed(7)
def c(name,rx,show=0,kind=None):
    r=re.compile(rx,re.I); b=[d for d in R if d['kind']=='negative' and r.search(d['text'])]; g=[d for d in R if d['kind']!='negative' and r.search(d['text'])]
    print(f"\n### {name}: neg {len(b)} pos {len(g)}")
    pool={'n':b,'p':g}.get(kind,b+g)
    for d in random.sample(pool,min(show,len(pool))):
        m=r.search(d['text']); print(' ',d['n'],d['text'][max(0,m.start()-70):m.end()+70].replace('\n',' '))
c('sickness wide','sick|nause|晕|暈|眩|тошн|укачи|酔|멀미|어지|vertig|mareo|marea|migrain|headache|head ?hurt|enjoo|tontur|mide|baş ?(ağr|dön)|头疼|头痛|dizz|puk|vomit|übel|nausé|nudno|нудот|нудит|мутит|кружится голова|вестибул|vestibul|queasy|mal (de|à la) t|mal des|吐了|想吐|伤眼|eyes? (hurt|strain)|mdł|zawrot|kotz|schwindel|cinetose|mareado|epilep',14,'n')
c('walking','walk|hold(ing)? ?(down)? ?w\\b|\\bw key|走路|步行|走来走去|赶路|跑图|бродил|ходилк|ходьб|идти|идешь|ходиш|걷|歩|marche|laufen|läuft|caminar|andar|andando|yürü|散步|一直走|往前走|按住w|按w|симулятор ход',0)
c('music pos','music|soundtrack|\\bosts?\\b|音乐|音樂|配乐|配樂|музык|саунд|音楽|음악|música|musique|müzi|musik|bgm|sound ?design|озвуч|jazz|爵士|曲|노래|브금|trilha|banda sonora|саундтр',10,'p')
