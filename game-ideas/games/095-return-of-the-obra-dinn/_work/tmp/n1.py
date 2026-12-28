import re
B='/home/user/gmwork/games/095-return-of-the-obra-dinn/'
p=B+'_work/notes.md';t=open(p,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80])
    t=t.replace(a,b)
rep("- Next: a check by somebody else; see Problems for what only the net can give.",
"""- 2026-12-28, first repair (report 095-1, 11 gaps): all gaps, exact corrections and small things mended, every one looked up in the reviews first; all "how often" figures in 03, 04, 06, 07, 08, 09 looked at again by reading samples of the hits; every "not found", "guess" and ° searched once more in all languages; `gm check` and `gm quotes` run at the end.
- Next: second check by somebody else; see Problems for what only the net can give.""")
rep("- The tallies per portion in this file are rough; the figures in 08, 09 and 12 come from the word lists at the end.",
"""- The tallies per portion in this file are rough; the figures in 08, 09 and 12 come from the word lists at the end.

Met in the first repair (2026-12-28):
- Still no website could be opened. Three more WebSearch calls (14 in all), titles and addresses only; the new titles stand in 12-sources.md.
- Not in any saved review, searched again in all languages: names of the first and the fourth mate, the gunner, helmsman, cook, purser, carpenter and stewards; who the about ten vanished people are; in which chapter the Dane is clubbed; who knifes the servant in the boat; who wounds Martin Perrott; why Liu Fusheng confesses. 02 and 05 say so or mark a guess.
- Word hits had been given as opinions in more places than the report names. Now each "how often" line says how many of the hits read mean it. The samples are small (mostly 14 to 20 hits), so the shares are rough.
- Five old counts (told backwards, detail, book, tutorial, one maker) couldn't be repeated with the lists noted below; they were counted again. Three lists caught wrong words and got stricter ones: price (Russian "сцена", Spanish "escena", Polish "scena" = scene), one maker (Chinese "第一人称" = first person), sickness ("ad nauseam").
- Wrong citations found by the repairer and mended: N463 instead of N464 (The Captain Did It, 03 and one more place), P275 for "Fear" in 07 (now P583, P740), P962 instead of P963 (only one captain, 01). All cited reviews of 330 characters or fewer were compared with the sentence that cites them; the longer ones only where a passage was mended.
- Slips of the report 095-1: percussion and drums are named in reviews (P88, P519), so they stay in 06; "P755" for the guarded chest and shell should be N755 (P755 is a joke about amnesia); N87 doesn't say that seven vanished "in one chapter" (N386 speaks of seven drowned by the kraken in one scene).
- "It-Beng Sia" and similar spellings in this file (beside P958) stand in no saved review: they came from the first writer's memory and are not used in the manual. The Chinese text has 谢一明 (Xie Yiming°), N112 has "Beng", P98 has "Bun-Lan Lim" and "Chioh Tan".
- Players disagree on how the kraken leaves (captain kills the captives: N672, N983, P100; the shell is given back: P820, P88) and on the cause of Bun-Lan Lim's death (strangled N345, N769; clawed P83, N769). Both versions stand in 02, 05 and 12.""")
rep('"Uncle Ming" = It-Beng Sia (谢一明)','"Uncle Ming" = 谢一明 (Xie Yiming°; the spelling "It-Beng Sia" that stood here is in no review)')
a=t.index("Further lists (counted for 08, 09, 12)")
e=t.find("\n",a); e=len(t) if e<0 else e
s=open(B+'_work/tmp/strict.py',encoding='utf-8').read()
def g(k): 
    m=re.search(r"^'"+re.escape(k)+r"':(r'.*'),$",s,re.M); return m[1]
new="""Short lists, counted again in the first repair (`_work/tmp/samp.py`; the numbers that stood here before, book 133/87, detail 157/230, backwards 22/53, tutorial 28/22, maker 42/175, couldn't be repeated):
```
'book':r'book|journal|logbook|日志|手记|журнал'                                     N 146 P 90
'detail':r'detail|细节|細節|детал'                                                N 142 P 203
'backwards':r'revers(e|ed) (order|chrono)|backwards|non.?linear|out of order|倒叙'  N 17 P 35
'tutorial':r'tutorial|教程|引导|обучени'                                          N 25 P 20
```

Strict lists of the first repair (`_work/tmp/strict.py`), used in place of U, M, part of L and the old list for one maker:
```
'price' (N 73 P 54):"""+g('price')+"""
'sore eyes, headache' (N 85 P 31):"""+g('eyes sore')+"""
'one maker' (N 34 P 173):"""+g('maker')+"""
'sickness' (N 83 P 49):"""+g('sick')+"""
```

How the samples were drawn: `samp.py WIDTH BAD GOOD KEY...` takes hits by chance with seed 95, `strict.py` with seed 7; each shown hit was read in its context and judged by hand. The results stand in the table of 12-sources.md, column "Hits read, and how many mean it"."""
t=t[:a]+new+t[e:]
open(p,'w',encoding='utf-8').write(t);print('ok',len(t))
