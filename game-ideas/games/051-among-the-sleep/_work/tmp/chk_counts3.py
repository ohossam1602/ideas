import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8') if l.strip()]
N=[r for r in R if r['kind']=='negative' and len(r['text'].strip())>0]
def rate(rx,sub):
    c=sum(bool(re.search(rx,r['text'],re.I)) for r in sub); return c,len(sub),round(100*c/max(1,len(sub)),1)
boring=r'boring|bored|walking sim|tedious|dull|скуч|нудн|无聊|sıkıcı|chato|entedia|aburri|langweil|ennuy|nudn'
new=[r for r in N if r['date']>='2024']
print('boring all',rate(boring,N),'2024+',rate(boring,new))
first=[r for r in N if r['date']<'2014-11']
print('neg May-Oct 2014',len(first))
price=r'price|expensive|overpriced|\$|€|£|worth|money|cost|дорог|цен[аеуы]|стоит|рубл|价|贵|块|钱|fiyat|pahal|caro|preço|precio|teuer|preis|geld|cher|prix'
print('price first',rate(price,first))
# length of VR around 2015-09
vr=[r for r in N if re.search(r'\bVR\b|oculus|virtual reality|виртуальн|虚拟',r['text'],re.I)]
import collections
print(collections.Counter(r['date'][:7] for r in vr).most_common(8))
