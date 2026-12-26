import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R={r['n']:r for r in (json.loads(l) for l in open('D:/Omar Games/games/020-electrician-simulator/_work/reviews/raw.jsonl',encoding='utf-8'))}
pat=re.compile(r'screw|solder|винт|шуруп|болт|пайк|паять|паяш|припо|螺丝|螺絲|焊|schraub|l[öo]t|\bvis\b|d[ée]viss|viss|soud|tornill|soldar|parafus|solda|śrub|lutow|vida|lehim|나사|납땜|ネジ|はんだ',re.I)
for n in 'N120 N187 N207 N224 N250 N251 N253 N254 N258 N261 N281 N287 N456 N512 N516 N521 N554 N643 N648 N678 N684 N702 N741 N776 N835 N875'.split():
    t=R[n]['text'].replace('\n',' '); m=pat.search(t)
    if m: print(n,'|',t[max(0,m.start()-90):m.end()+90])
