import sys,re; sys.path.insert(0,"/home/claude/gmwork/games/069-gang-beasts/_work/tmp")
import tot
F="/home/claude/gmwork/games/069-gang-beasts/12-sources.md"
t=open(F).read()
M={"08-1 friends":"L2","08-2 laughter":"L1","08-3 one room":"L4","08-4 soft bodies":"L3","08-5 stages":"L5","08-6 costumes":"L6","08-7 family":"L8","08-8 look":"L12","08-9 grab, throw":"L11","08-10 easy, deep":"L7","08-11 funny faults":"L9","08-12 sound":"L10","08-13 climb, break":"L14","08-14 weak machines":"L13",
"09-1 connection":"D1","09-1 with friends":"D3","09-2 controls":"D6","09-3 faults":"D11","09-4 lag":"D2","09-5 knock-outs, luck":"D4","09-5 worse after updates":"D5","09-6 price":"D7","09-7 slow, abandoned":"D10","09-8 menus, settings":"D12","09-9 pads, eight players":"D16","09-10 no tutorial":"D13","09-11 too little":"D9","09-12 pauses":"D21","09-13 costumes":"D23","09-14 alone":"D19","09-15 empty":"D8","09-16 climbing":"D14","09-17 others":"D15","09-18 performance":"D17","09-19 camera":"D22","09-20 language":"D18","09-20 cross-play":"D20"}
out=[];used=set()
for l in t.split("\n"):
    m=re.match(r"\| (0[89]-\d+ [^|]*?) \| (positive|negative) \| (\d+) \| (\d+) \| (.*)$",l)
    if m and m[1] in M:
        k=M[m[1]]; used.add(k)
        l=f"| {m[1]} | {m[2]} | {m[3]} | {m[4]} | {len(tot.fin(k))} | {m[5]}"
        out.append(l)
        if m[1]=="09-20 cross-play":
            for a,h,k2 in (("09-1 no online at all","negative","D28"),("09-1 own servers missing","negative","D27"),("09-2 hands that aim by themselves","negative","D25"),("09-17 strangers too practised","negative","D26"),("09-21 no own stages, no own rules","negative","D24"),("09-21 the same wish","positive","L15"),("08-5 stages named only to ask for more","positive","L17"),("08-15 Remote Play as a plus","positive","L16")):
                out.append(f"| {a} | {h} | - | - | {len(tot.fin(k2))} | none: marked one by one while reading |")
        continue
    if l=="| Point | Half | Raw hits | Counted | Word list |": l="| Point | Half | Raw hits | First count | Second count (used) | Word list |"
    if l=="|---|---|---|---|---|" and out and out[-1].startswith("| Point | Half"): l="|---|---|---|---|---|---|"
    out.append(l)
t="\n".join(out); print(len(used),len(M),set(M.values())-used)
def r(a,b):
    global t
    print(t.count(a)); t=t.replace(a,b)
r("4. One reader, one pass: a few wrong or missed reviews in a hundred are possible. Praise or anger in words outside a list is missing, so the counts are lower limits.\n5. The numbers of the counted reviews stand in `_work/counts.md`; the script is `_work/tmp/counts.py`.",
"""4. These first counts missed whatever is said in other words. So in January 2027 everything was counted again, with the first marks beside each review. Negative half: all 1,000 read a second time (long ones that no file cites mostly to the first 650 to 1,000 characters, 40 of them also at the end; the 71 longest cited ones whole). Positive half: not read whole again; a second, wider word list for each point over all 998, each new hit read.
5. The second count is the one used in the manual. It is higher nearly everywhere; 09-17 lost four reviews that did not fit (N131, N143, N246, N584) and won three (N368, N410, N756). Some cases are matters of judgement: one reader more or less strict would differ by some reviews in each point. The positive half can still miss praise in quite unusual words.
6. Shares per time are taken over the reviews of that time in the sample: negative 127, 229, 242, 277, 125; positive 172, 194, 224, 292, 116 (before 21 December 2016; to the end of 2018; 2019 to 2021; 2022 to July 2025; August 2025 to December 2026).
7. The numbers of the counted reviews stand in `_work/counts.md`; the first script is `_work/tmp/counts.py`, the second `_work/tmp/tot.py`.""")
r("Other counts: sound that is lost (nine reviews, named in 06)","Other counts: sound that is lost (twelve reviews, named in 06)")
r("wins between 3 and 8 (P968)","wins between 3 and 8 (P968, himself not sure), hanging on with feet up (P205), Iran shut out of online play (N456), the promise of own maps (N267)")
open(F,"w").write(t)
