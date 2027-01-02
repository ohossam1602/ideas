import json,re
import statistics as s
rows=[json.loads(l) for l in open('/home/user/gmwork/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl',encoding='utf8')]
neg=[r for r in rows if r['kind']!='positive']; pos=[r for r in rows if r['kind']=='positive']
print(set(r['kind'] for r in rows),len(neg),len(pos))
h=[r['hours_then'] or 0 for r in neg]; t=[r['hours_total'] or 0 for r in neg]
print('neg median',s.median(h),'<2h',sum(x<2 for x in h),'<1h',sum(x<1 for x in h),'4-7',sum(4<=x<=7 for x in h),sum(4<=x<7 for x in h), 'tot<2',sum(x<2 for x in t),sum(x<1 for x in t),'tot4-7',sum(4<=x<=7 for x in t),'ref',sum(bool(r['refunded']) for r in neg))
print('pos med',s.median([r['hours_then'] or 0 for r in pos]))
def c(pat,rs): return [r['n'] for r in rs if r['n'] and re.search(pat,r['text'] or '',re.I)]
for name,p in [('narr','narrat|рассказчик|диктор|закадров|erzähl|旁白|narrad|narrateur|ナレ|내레'),('survivor','without dying|no[- ]death|deathless|一命|без смерт|ohne zu sterben|sin morir|sem morrer|sans mourir|survivor|不死|無死|无死|ノーデス'),('dark','too dark|слишком темн|zu dunkel|太暗|太黑|very dark|insanely dark|escuro|oscuro'),('walking simulator','walking[- ]?sim|симулятор ходьбы|бродилк|走路模拟|步行模拟|laufsimul')]:
    a=c(p,neg); b=c(p,pos); print(name,len(a),len(b)); print(' ',a[:40],b[:60])
