import sys,re,io,contextlib
sys.path.insert(0,'/home/claude/gmwork/games/080-pummel-party/_work/tmp')
with contextlib.redirect_stdout(io.StringIO()):
    from final import X,LI,TT,L,MG
def w(p):
    p=re.sub(r'\\b','',p);p=p.replace('\\s',' ').replace('\\S','.').replace('|',' / ')
    return p
name={'disconnect':'Connection and drop-outs (09-6)','bug':'Bugs (09-1)','controls':'Controls (09-2)','slow':'Waiting (09-7)','comeback':'Strong get stronger (09-4)','luck':'Luck (09-5)','repet':'Repetition (09-10)','whois':'Where am I (09-8)','noplayers':'Empty lists, thrown out (09-11)','targeted':'Ganged up on (09-11)','abandon':'Left alone by the makers (09-12)','sound':'Sound (09-14, 06)','friendship':'Broken friendship (08-1)','laugh':'Laughing (08-2)','minig_good':'Minigames good (08-3)','workshop':'Workshop (08-4)','better':'Nearest to the model (08-5)','items':'Certain items (08-10)','look':'Look (08-11, 04)','easy':'Quickly learned (08-12)'}
out=['| Subject | Side | Words (without regard to capitals) | Raw hits | False, taken out | Added by reading | Result |','|---|---|---|---|---|---|---|']
for (k,s),(ex,add) in X.items():
    R=re.compile(TT[k],re.I);h={int(r['n'][1:]) for r in L if r['n'][0]==s and R.search(r['text'])}
    f=(h-set(ex))|set(add);ex=sorted(e for e in ex if e in h)
    out.append(f"| {name[k]} | {s} | {w(TT[k])} | {len(h)} | {', '.join(s+str(e) for e in ex) or 'none'} | {', '.join(s+str(a) for a in add) or 'none'} | **{len(f)}** |")
h={int(r['n'][1:]) for r in L if r['n'][0]=='N' and re.search(MG,r['text'],re.I)};ex=[5,12,167,282,494,779,815,822,839]
out.append(f"| Minigames poor (09-3) | N | {w(MG)} | {len(h)} | {', '.join('N'+str(e) for e in ex if e in h)} | none | **{len(h-set(ex))}** |")
hand=['| Subject | Reviews that count | Result |','|---|---|---|']
nm={'settings P':'Settings praised (08-7)','same room P':'One room, family (08-6)','bots P':'Bots with approval (08-13)','price ok P':'Price good (08-8)','wait sale P':'Wait for a sale (08-8)','updates P':'Thanks for updates (08-9)','price bad N':'Not worth the money (09-13)','unclear N':'Nothing explained, no practice (09-9)','present N':'Present box (09-15)','awards N':'Awards (09-16)','bots N':'Bots bad (09-17)','transl N':'Translation bad or missing (09-9)'}
for k,v in LI.items():
    s=k[-1];hand.append(f"| {nm[k]} | {', '.join(s+x for x in v.split())} | **{len(v.split())}** |")
hand.append("| Look bad (04) | N76, N132, N341, N448, N576, N617, N629, N674, N681, N698, N732, N786, N839, N877, N882, N968, N984 | **17** |")
hand.append("| Minigames always the same course (09-10) | N51, N52, N60, N95, N105, N165, N167, N191, N196, N218, N229, N231, N249 | **13** |")
raw="Raw hits that were not checked one by one, and are called raw in the text: the model game's name N 135, P 183; bugs P 45; connection P 22; luck P 59; needing friends N 19, P 40; Monopoly and its Chinese name N 14, P 32."
t=open('/home/claude/gmwork/games/080-pummel-party/_work/tmp/12head.md').read()
t=t.replace('@@WORDS@@','\n'.join(out)).replace('@@HAND@@','\n'.join(hand)).replace('@@RAW@@',raw)
open('/home/claude/gmwork/games/080-pummel-party/12-sources.md','w').write(t)
