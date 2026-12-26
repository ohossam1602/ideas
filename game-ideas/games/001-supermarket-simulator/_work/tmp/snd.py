import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rv=[json.loads(l) for l in open('D:/Omar Games/games/001-supermarket-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
mus=re.compile(r'\bmusic|musik|musique|música|musica|музык|müzik|音乐|音樂|音楽|음악|soundtrack|muzyk|\bradio\b|\bsongs?\b|canci[oó]n|ambiance sonore',re.I)
snd=re.compile(r'sound ?effects?|\bsounds? (of|is|are|effects|design)\b|\b(the|no|some|scanning|scanner|beep\w*) sounds?\b|\bsfx\b|\baudio\b|\bnois(e|y)\b|\bbeep|звук|声音|聲音|効果音|音が|効果音|효과음|ses efekt|sesler|dźwięk|udźwiękow|geräusch|bruitage|sonido|\bbruit\b|bande[- ]son|suara',re.I)
a=[r for r in rv if mus.search(r['text'])]; b=[r for r in rv if snd.search(r['text'])]
u=[r for r in rv if mus.search(r['text']) or snd.search(r['text'])]
print('music',len(a),'sound',len(b),'union',len(u))
import random
random.seed(1)
for r in random.sample(u,14):
    t=re.sub(r'\s+',' ',r['text']); m=mus.search(t) or snd.search(t)
    print(r['n'],t[max(0,m.start()-45):m.end()+45])
