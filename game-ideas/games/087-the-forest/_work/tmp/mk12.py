import re,runpy
B='/home/claude/gmwork/games/087-the-forest/'
ns=runpy.run_path(B+'_work/tmp/count.py',run_name='x'); T=ns['T']
cnt={}
for l in open(B+'_work/tmp/counts-final.txt'):
    m=re.match(r'== (\w\d\d) .*?: (\d+) of (\d+) = (\d+)% \(early access (\d+)\); other side (\d+)',l)
    if m: cnt[m.group(1)]=m.groups()[1:]
prec=dict(x.split('=') for x in '''D01=16 of 20
D02=18 of 20
D03=15 of 20
D04=14 of 20
D05=19 of 20
D06=19 of 20
D07=16 of 20
D08=14 of 20
D09=18 of 20
D10=18 of 20
D11=20 of 20
D12=15 of 20
D13=17 of 20
D14=17 of 20
D15=12 of 20
D16=12 of 20, 4 more meant faults at the end
D17=14 of 20
D18=16 of 16 speak of VR, 9 call it bad
D19=17 of 20
D20=8 of 12
L01=15 of 20
L02=18 of 20
L03=16 of 20
L04=11 of 20
L05=19 of 20
L06=13 of 20
L07=counts mentions, praise not separated
L08=counts mentions, praise not separated
L09=15 of 20
L10=15 of 20
L11=19 of 20 speak of it
L12=19 of 20 speak of it
L13=11 of 20
L14=9 of 20'''.split('\n'))
core={'D01':'constant attack, endless waves, overwhelming, relentless','D02':'pointless base, no reason to build, destroys the base','D03':'cave near dark, maze, lost, boring, same','D04':'no tutorial, look it up, wiki, no clue','D05':'bug, glitch, crash, freeze','D06':'lost save, lost items, corrupted, no autosave','D07':'cheater, hacker, kicked, banned, griefer','D08':'desync, disconnect, cannot join, lag, server broken','D09':'unfinished, abandoned, slow updates, still alpha','D10':'boring, repetitive, nothing to do, empty','D11':'combat near clunky, bad, stiff; bullet sponge','D12':'grind, chop trees for hours, carry only two','D13':'inventory, menu, controls near clunky, confusing; rebind','D14':'optimised, fps, stutter','D15':'too easy, no challenge, suitcases respawn','D16':'story, plot, ending, boss near bad, weak, disappointing','D17':'die near plane, lose everything, start over','D18':'VR','D19':'price, expensive, region','D20':'motion sickness, dizzy, nausea','L01':'with friends, co-op, multiplayer','L02':'scary, horror, atmosphere, tense','L03':'AI, cannibals near smart, amazing','L04':'building near fun, freedom, love','L05':'graphics, beautiful, scenery','L06':'story, ending near good, great','L07':'explore, cave','L08':'craft, inventory, bag','L09':'price, cheap, worth, sale','L10':'devs, update, patch','L11':'chop trees, lumberjack','L12':'sound, audio, music','L13':'eat cannibals, forgot son, Timmy','L14':'memories, childhood, years later'}
rows=[];pats=[]
for k,(kind,p) in T.items():
    c,name=k.split(' ',1); a=cnt[c]
    rows.append(f'| {c} | {name} | {"negative" if kind=="N" else "positive"} | {a[0]} of {a[1]} | {prec[c]} | {core[c]} |')
    pats.append(f'{c}  {p}')
nt=open(B+'_work/tmp/names.py').read(); names=dict(re.findall(r"""['"]([^'"]*(?:'[^'"]*)?)['"]:r['"](.*?)['"][,}]""",nt.split('T={')[1].split('\nRB')[0]))
body=open(B+'_work/tmp/12-body.md').read()
body=body.replace('@@ROWS@@','\n'.join(rows)).replace('@@PATS@@','\n'.join(pats)).replace('@@NAMES@@','\n'.join(f'{k}  {v}' for k,v in names.items()))
open(B+'12-sources.md','w').write(body); print(len(rows),len(names),len(body))
