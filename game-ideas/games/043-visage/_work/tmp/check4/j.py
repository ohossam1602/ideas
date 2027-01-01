exec(open('/home/claude/gmwork/games/043-visage/_work/tmp/check4/c.py').read().split("if __name__")[0])
import re
def s(n,p):
    t=[r for r in rs if r['n']==n][0]['text']; print(n,[re.sub(r'\s+',' ',t[max(0,m.start()-150):m.end()+150]) for m in re.finditer(p,t,re.I)][:3])
s('P412','Долорес|час(ов|а)'); s('P397','40|час'); s('N227','hour'); s('N28','Todes|sterb|tot'); s('N845','choking|удуш|загруз'); s('P340','dance')
s('N686','ESC|paus'); s('N695','pausa|esc'); s('N620','暂停|ESC'); s('P976','pau'); s('P485','pau'); s('P337','pau|esc')
# restraint sample and pause fans
for n,w in hits('p-pause',3,70,80): print('PP',n,w[:330])
for n,w in hits('n-pause',3,70,80): print('NP',n,w[:330])
