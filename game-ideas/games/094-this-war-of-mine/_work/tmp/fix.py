import re
s="""P20 EMO ANTI ATMO ART SURV; P21 EMO; P22 EMO; P23 ART MUS EMO; P24 EMO; P25 ANTI EMO; P26 SURV ANTI; P27 SURV EMO; P28 ANTI; P29 SURV ART MUS EMO; P30 ANTI EMO STORY; P31 ANTI EMO ATMO SLOW; P32 ANTI THINK; P33 ANTI EMO THINK; P34 EMO ART SURV; P35 -; P36 ATMO ART ANTI CTRL; P37 MUS ATMO EMO; P38 EMO STORY ANTI; P39 SURV ATMO ART MUS EMO NOTUT; P40 SURV; P41 ANTI; P42 STORY REPL EMO CHAR; P43 SURV REPL EMO; P44 EMO STORY MUS ART SURV COMB; P45 ATMO ART THINK BUG; P46 ANTI EASY; P47 ANTI EMO; P48 ADD THINK; P49 ANTI; P50 ANTI SURV EMO; P51 ATMO MUS REPL; P52 SURV REPL EMO; P53 EMO; P54 SURV EMO; P55 STORY; P56 ATMO EMO ART; P57 EMO; P58 EMO ANTI SURV REP; P59 ART EMO REPL REP; P60 SURV ADD ART MUS; P61 ANTI EMO ART; P62 -; P63 -; P64 SURV; P65 -; P66 STORY; P67 ANTI THINK; P68 SURV; P69 STORY EMO REPL"""
new=[x.strip() for x in s.split(';')]
L=open('codes.txt').read().splitlines()
keep=[l for l in L if not re.match(r'P([2-6]\d)( |$)',l)]
open('codes.txt','w').write('\n'.join(keep+new)+'\n')
ids=[l.split()[0] for l in keep+new]
print(len(L),len(ids),len(set(ids)),len(new)); print(ids[:2],ids[-3:])
# drop the loose facts block
n=open('notes.md').read(); i=n.index('## Facts from P20-P69'); print(n[i-300:i]); open('notes.md','w').write(n[:i])
