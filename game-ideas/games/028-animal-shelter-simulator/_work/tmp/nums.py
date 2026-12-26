import json,re
base='D:/Omar Games/games/028-animal-shelter-simulator/_work/'
pat=re.compile(r'(\d[\d.,  ]*\d|\d+)\s*(k\b|\$|coins?|gold|dollars?|bucks|points?|rep\b|reputation|монет|денег|очк|репутац|金|元|声望|点|円|ポイント|münzen|geld|punkte|pièces|pieces|points|puntos|monedas|monet|pkt|puan|para)|(\$)\s*(\d[\d.,]*)',re.I)
out=[]
for l in open(base+'reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); t=d['text']
    for m in pat.finditer(t):
        s=t[max(0,m.start()-70):m.end()+70].replace('\n',' ')
        out.append((d['n'],s))
import sys
sys.stdout.reconfigure(encoding="utf-8")
print(len(out))
kw=re.compile(r'adopt|earn|donat|reward|give you|per (dog|cat|animal|pet)|star|build|kennel|cage|clinic|cost|price|reput|level|upgrade|ticket|приют|здани|стоит|стоимост|усынов|звезд|клиник|建|领养|收养|星|级|館|棟',re.I)
for n,s in out:
    if kw.search(s): print(n,'|',s)
