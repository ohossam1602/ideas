import json,re,sys
revs=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
def usable(d): return len(d['text'].split())>1 or len(d['text'])>15
pos=[d for d in revs if d['kind']=='positive']
neg=[d for d in revs if d['kind']=='negative']
def cnt(rs,pat):
    r=re.compile(pat,re.I)
    return sum(1 for d in rs if r.search(d['text']))
short=r'\bshort\b|too expensive|overpriced|not worth|\bpric(e|ed)\b|[0-9] ?hours?\b|\bhour and|€|£|корот|цена|дорого|за такие деньги|corto|caro\b|precio|curto|court\b|cher\b|trop cher|kısa|pahalı|krótk|drogo|drogi|太短|价格|kurz\b|teuer|curta'
freedom=r'pick(ed|ing)? ?up|throw(ing|n)?\b|\bstack|break(ing)? (the )?window|physics|freedom|свобод|физик|бросать|кидать|libertad|liberdade|liberté|fizyk'
guide=r'\bguide\b|walkthrough|\bhint|confus|no idea|what to do|прохожден|подсказ|непонятно|не понятно|guía|guia\b|tutorial|indicac|poradnik|rehber'
print('neg',len(neg),'pos',len(pos))
for name,pat in [('short/price',short),('freedom',freedom),('guidance',guide)]:
    print(name,'neg',cnt(neg,pat),'pos',cnt(pos,pat))
