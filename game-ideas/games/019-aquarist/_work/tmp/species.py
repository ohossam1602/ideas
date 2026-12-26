import re,sys,json,os
base=sys.argv[1]
words="tetra gourami barb rasbora danio betta guppy guppies molly platy swordtail discus angelfish angel cichlid oscar catfish pleco cory corydoras loach koi goldfish shrimp crab snail lobster eel moray lionfish grouper wrasse parrotfish butterflyfish butterfly tang surgeonfish damselfish chromis clownfish anthias hawkfish goby blenny mandarin seahorse pipefish puffer boxfish triggerfish filefish shark stingray ray turtle octopus squid cuttlefish jellyfish nautilus starfish urchin anemone trout bass pike perch carp roach rudd stickleback sturgeon gar arowana arapaima piranha pacu knifefish snakehead salmon cod halibut tuna sunfish mahi marlin swordfish barracuda axolotl frog newt minnow killifish bream snapper porcupinefish rabbitfish spinefoot unicornfish squirrelfish mackerel cardinalfish ramirezi zander wels bichir hatchetfish plaice flounder anglerfish coelacanth beluga dolphin whale orca narwhal penguin seal walrus isopod clam oyster squid char grayling pollock wolffish lumpfish herring capelin sculpin".split()
rx=re.compile(r"((?:[A-Za-z'’-]+ ){0,3})\b("+"|".join(sorted(set(words),key=len,reverse=True))+r")(s|es)?\b",re.I)
news=open(os.path.join(base,'_work/steam/news.md'),encoding='utf-8').read().split('\n')
cur='';out={}
for i,l in enumerate(news,1):
    m=re.match(r'#+ .*?(\d{4}-\d{2}-\d{2})',l) or re.search(r'(\d{4}-\d{2}-\d{2})',l) if l.startswith('#') else None
    if m: cur=m.group(1)
    for m in rx.finditer(l):
        w=m.group(2).lower()
        out.setdefault(w,[]).append((i,cur,m.group(0).strip()))
for w in sorted(out):
    seen=[];s=set()
    for i,c,t in out[w]:
        k=t.lower()
        if k in s: continue
        s.add(k); seen.append(f"{t} ({c or i})")
    print(w,len(out[w]),':',' | '.join(seen[:22]))
