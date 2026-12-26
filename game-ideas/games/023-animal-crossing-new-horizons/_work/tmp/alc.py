import sys,glob,re,os,json; sys.path.insert(0,r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\tmp')
from db import D
pat=re.compile(r'\b(pork|ham|bacon|sausage|wine|beer|sake|champagne|cocktail|whisky|whiskey|rum|vodka|liquor|tobacco|cigar|cigarette|pipe|casino|roulette|slot machine|dice|cards|tarot|crystal ball|fortune|horoscope|zodiac|astrolog\w*|wand|magic)\b',re.I)
for p in glob.glob(os.path.join(D,'raw-githubusercontent-com-norviah-*.txt')):
    k=os.path.basename(p).split('data-')[-1][:30]
    try:
        t=open(p,encoding='utf-8').read(); d=json.loads(t[t.index('['):])
    except Exception: continue
    names=set()
    for x in d:
        n=x.get('name','') if isinstance(x,dict) else ''
        if pat.search(str(n)): names.add(n)
    if names: print(k,len(names),sorted(names)[:30])
