import re,sys
sys.path.insert(0,"/home/claude/gmwork/games/069-gang-beasts/_work/tmp")
import tot
t=open(tot.B+"counts.md").read()
raw=dict(re.findall(r"^## ([DL]\d+): .*?raw hits (\d+)",t,re.M))
N=dict(L1="08-2 laughter",L2="08-1 friends",L3="08-4 soft bodies",L4="08-3 one room",L5="08-5 stages",L6="08-6 costumes",L7="08-10 easy to start, deep to master",L8="08-7 family",L9="08-11 funny faults",L10="08-12 sound",L11="08-9 grab and throw",L12="08-8 look",L13="08-14 weak machines",L14="08-13 climb and break",L15="09-21 positive reviews that ask for a workshop, an editor or mods",L16="08-15 Remote Play as a plus",L17="08-5 positive reviews that name stages only to ask for more",
D1="09-1 servers and connection",D2="09-4 lag",D3="09-1 own friends cannot join",D4="09-5 knock-outs, weak hits, luck",D5="09-5 worse than before",D6="09-2 controls",D7="09-6 price",D8="09-15 empty rooms",D9="09-11 too little",D10="09-7 slow or abandoned",D11="09-3 faults",D12="09-8 menus",D13="09-10 nobody explains",D14="09-16 climbing",D15="09-17 the others",D16="09-9 pads and local play",D17="09-18 performance",D18="09-20 language",D19="09-14 alone",D20="09-20 cross-play",D21="09-12 pauses between rounds",D22="09-19 camera",D23="09-13 costumes give strength",D24="09-21 no workshop, no maps of one's own, no own rules",D25="09-2 the automatic aim of the hands",D26="09-17 beginners beaten by the practised, strangers or friends",D27="09-1 own servers and the server tool missing",D28="09-1 no online at all (tester years)")
o=["# Counts by hand: which reviews count for which point","",
"Second count (first repair, January 2027). The first lists were made from word hits only. For the lists D all 1,000 negative reviews were then read a second time beside their first marks (long ones: the first 650 to 1,000 characters, and the ends of 40 of them; those the manual cites whole); for the lists L the 998 positive reviews were searched with a second, wider word list and each new hit was read. D24 to D28 and L15 to L17 are new. A dash for raw hits means: no word list, found while reading.",
"Per time: before 21 December 2016 / to the end of 2018 / 2019 to 2021 / 2022 to July 2025 / August 2025 to December 2026. All negative ones: 127, 229, 242, 277, 125. All positive ones: 172, 194, 224, 292, 116.",""]
ks=sorted(set(tot.S)|set(tot.A),key=lambda x:(-ord(x[0]),int(x[1:])))
for k in ks:
    h="N" if k[0]=="D" else "P"; s=sorted(tot.fin(k))
    o+= [f"## {k}: {len(s)} of {1000 if h=='N' else 998} ({h}), raw hits {raw.get(k,'-')}; {N[k]}; per time {', '.join(map(str,tot.per(s,h)))}"," ".join(f"{h}{n}" for n in s),""]
open(tot.B+"counts.md","w").write("\n".join(o))
