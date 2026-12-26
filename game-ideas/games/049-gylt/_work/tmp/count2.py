import json,re
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def cnt(p):
    rx=re.compile(p,re.I)
    out={}
    for k in ('positive','negative'):
        out[k]=[r for r in rows if r['kind']==k and rx.search(r['text'])]
    return out
for name,p in {
 'map': r'\bmap\b|mapa|carte\b|karte|карт[аыуе]\b|地图|地圖|지도',
 'comic': r'comic|cómic|bande dessin|bd\b|комикс|漫画|漫畫|만화|quadrinhos|hq\b|komiks',
 'comic_nocomical': r'comic(?!al)|cómic|bande dessin|комикс|漫画|漫畫|만화|quadrinhos|komiks',
 'cutscene': r'cut\s*-?scene|cinemat|zwischensequenz|кат-?сцен|过场|過場|컷신|cinemát',
 'guide': r'walkthrough|\bguide|guía|guia|гайд|攻略|공략|anleitung|soluce|poradnik',
 'boring/repetitive': r'boring|repetiti|aburrid|repetitiv|ennuy|répétit|langweil|eintönig|скуч|однообраз|无聊|無聊|重复|重複|지루|반복|chato|entedi|nudn|powtarz',
 'bugs': r'\bbug|crash|glitch|баг|вылет|闪退|閃退|버그|튕|absturz|plant',
 'endings': r'ending|final|fin\b|finale|ende\b|enden\b|концовк|结局|結局|엔딩',
}.items():
    o=cnt(p); print(f"{name}: {len(o['positive'])} / {len(o['negative'])}")
