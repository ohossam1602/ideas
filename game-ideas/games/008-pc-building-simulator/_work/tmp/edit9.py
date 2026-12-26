def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:60]); return t.replace(a,b)
import glob
p=glob.glob('01-*.md')[0]; t=open(p,encoding='utf-8',newline='').read()
t=rep(t,'so taking everything out solves every case (ComputerBase 2018-04-02).','''so taking everything out solves every case (ComputerBase 2018-04-02).

**Rules of the repair** (patch notes): a new part must be of a similar kind to the broken one; a processor that gets too hot first slows itself down; an unstable overclock or a graphics card that gets too hot gives a blue screen. Two cards in a badly cooled case were the usual cause of that, so the studio let players compare case fans.''')
open(p,'w',encoding='utf-8',newline='').write(t); print('ok')
