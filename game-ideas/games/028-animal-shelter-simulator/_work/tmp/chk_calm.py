import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
pos=[d for d in rv if d['kind']=='positive']
calm=r'relax|calm|chill|cozy|cosy|sooth|peaceful|therapeu|unwind|stress[- ]?(free|relie|less)|no stress|entspann|beruhig|gemütlich|ruhig|расслаб|спокой|уютн|放松|解压|轻松|休闲|治愈|癒|のんびり|ほのぼの|まったり|힐링|relaks|odpręż|spokoj|détend|détente|paisible|apaisant|relaj|tranquil|relaxante|relaxant|rahatla|huzur|stres at|terapi|relaxace|pohod|rilass|ontspan|avkoppl|rauh|\bzen\b|wholesome|comfort|laid[- ]?back|no pressure|easy[- ]going|peace|pleasant|serene|destress|de-stress|mental health|anxiety|depress|心情|舒服|舒适|舒緩|舒缓|静|靜|편안|마음|nyugi|avslapp|rentout|huojenn|tranqui|sereno|quiet'
r=re.compile(calm,re.I)
h=[d for d in pos if r.search(d['text'])]
print(len(h))
import random
random.seed(5)
non=[d for d in pos if not r.search(d['text'])]
print('nonmatching',len(non))
for d in random.sample(non,45):
    print(d['n'], d['language'][:3], d['text'][:220].replace(chr(10),' '))
