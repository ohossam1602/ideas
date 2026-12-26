import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
names={'Cooking Simulator':r'cooking\s*sim(ulator)?\b|\bCS2?\b(?=.{0,40}cook)|料理模拟器|烹饪模拟器|모의\s*요리|쿠킹\s*시뮬|симулятор\s*готовки',
'Overcooked':r'over\s*cooked|overcook\b|胡闹厨房|煮糊了|오버쿡',
'PlateUp':r'plate\s*up|플레이트업',
'Cooking Mama':r'cooking\s*mama|cookin\'?\s*mama|料理妈妈|쿠킹\s*마마',
'Cook Serve Delicious':r'cook,?\s*serve',
'Sims':r'\bthe\s*sims\b|\bsims\s*[234]\b|模拟人生',
'Two Point':r'two\s*point',
'Pizza (Good Pizza etc)':r'good pizza|pizza maker|pizza connection',
'Dave the Diver':r'dave the diver|潜水员戴夫',
'Stardew':r'stardew|星露谷',
'Cafe Owner / Chef RPG / others':r'chef rpg|cafe owner|bakery simulator|kebab chefs|food truck|unpacking|power\s*wash|house flipper|car mechanic|gas station|supermarket sim',
'Ratatouille':r'ratatouille\s*(movie|film|game)|料理鼠王',
}
for k,v in names.items():
    rx=re.compile(v,re.I)
    hits=[r['n'] for r in rows if rx.search(r['text'])]
    print(k,len(hits),sum(h[0]=='N' for h in hits),sum(h[0]=='P' for h in hits),hits[:40])
