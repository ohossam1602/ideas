import re,sys,json,glob
base='D:/Omar Games/games/019-aquarist'
words="tetra gourami barb rasbora danio betta guppy molly platy swordtail discus angelfish cichlid oscar catfish pleco corydoras loach koi goldfish shrimp crab snail lobster eel moray lionfish grouper wrasse parrotfish butterflyfish tang surgeonfish damselfish clownfish anthias hawkfish goby blenny mandarin seahorse pipefish puffer pufferfish boxfish triggerfish filefish shark stingray ray turtle octopus cuttlefish jellyfish nautilus starfish urchin anemone trout bass pike perch carp roach rudd stickleback sturgeon gar arowana arapaima piranha snakehead salmon cod halibut tuna sunfish mahi barracuda axolotl frog minnow killifish bream snapper pineapplefish sailfin flowerhorn frogfish gurnard datnoid sweetlips dorado acara hatchetfish knifefish lookdown anglerfish coelacanth whale dolphin seal walrus penguin clam oyster narwhal beluga sturgeon grayling".split()
rx=re.compile(r"((?:[A-Za-z'’-]+ ){0,2})\b("+"|".join(sorted(set(words),key=len,reverse=True))+r")(s|es)?\b",re.I)
content=open(base+'/02-content.md',encoding='utf-8').read().lower()
texts=[]
for l in open(base+'/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); texts.append((r['n'],r['text']))
    if r.get('developer_answer'): texts.append((r['n']+' dev',r['developer_answer']))
for f in glob.glob(base+'/_work/pages/steamcommunity*.txt')+glob.glob(base+'/_work/pages/aywren*.txt'):
    texts.append((f.split('/')[-1][:30],open(f,encoding='utf-8').read()))
out={}
for n,t in texts:
    for m in rx.finditer(t):
        w=m.group(2).lower(); phrase=m.group(0).strip()
        out.setdefault(w,{}).setdefault(phrase.lower(),n)
for w in sorted(out):
    if w in content: continue
    print(w,':',' | '.join(f"{p} [{n}]" for p,n in list(out[w].items())[:8]))
