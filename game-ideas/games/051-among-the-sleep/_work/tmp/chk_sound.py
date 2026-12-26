import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
P=[r for r in R if r['kind']=='positive' and r['text'].strip()]
def strip(t): return re.sub(r'music ?box|sounds? (like|fun|good to me|interesting)|that sounds|it sounds','',t,flags=re.I)
rx=r'\bsounds?\b|\baudio\b|\bmusic\b|soundtrack|voice ?(act|over)|\bvoices?\b|звук|музык|озвуч|саундтрек|音效|音乐|配音|声音|音樂|sesler|\bses\b|müzik|\bsom\b|sonoplast|trilha|sonido|música|banda sonora|sonoro|sound|geräusch|\bmusik\b|bande son|ambiance sonore|dźwięk|muzyk'
c=[r for r in P if re.search(rx,strip(r['text']),re.I)]
print(len(c))
by={}
for r in c: by[r['language']]=by.get(r['language'],0)+1
print(by)
import random
random.seed(7)
for r in random.sample([r for r in c if r['language']=='english'],24):
    t=strip(r['text']).replace('\n',' '); m=re.search(rx,t,re.I)
    print(r['n'],t[max(0,m.start()-70):m.start()+60])
print('--- other languages')
random.seed(11)
for r in random.sample([r for r in c if r['language']!='english'],18):
    t=strip(r['text']).replace('\n',' '); m=re.search(rx,t,re.I)
    print(r['n'],r['language'][:3],t[max(0,m.start()-50):m.start()+60])
