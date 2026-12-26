import re, sys
exec(open('mix2.py',encoding='utf-8').read().split("\ndef show")[0])
log=set(); test(ALT,log)
right={x[0] for x in ALL}-{x[0] for x in test(ALT)}
need=set()
for i,L in list(V1.items()):
    for x,z in list(L):
        keep=list(V1[i]); V1[i]=[r for r in keep if r!=(x,z)]
        if right & {q[0] for q in test(ALT)}: need.add((i,x,z))
        V1[i]=keep
for (i,x),z in ALT.items():
    if right & {q[0] for q in test({a:b for a,b in ALT.items() if a!=(i,x)})}: need.add((i,x,z))
p='../../02-content.md'
s=open(p,encoding='utf-8',newline='').read()
a=s.index('## 8a.'); b=s.index('## 8b.')
sec=s[a:b]
lines=sec.split('\n'); out=[]; n1=n2=0
for L in lines:
    c=[x.strip() for x in L.strip().strip('|').split('|')]
    if L.startswith('| Ingredient |'):
        L='| Ingredient | Adds | Turns old effect into new (bold: a printed mix needs it) | Second result, if the first is already there |'
    elif L.startswith('|') and len(c)==4 and c[0]!='---' and not L.startswith('|---'):
        ing={'mouth wash':'Mouth Wash','flu medicine':'Flu Medicine','energy drink':'Energy Drink','motor oil':'Motor Oil','mega bean':'Mega Bean','horse semen':'Horse Semen'}.get(c[0].lower(),c[0])
        cells=[]
        for x,z in [r for r in V1[ing]]:
            t=f'{x} → {z}'
            if (ing,x,z) in need: t=f'**{t}**'; n1+=1
            if (ing,x,z) in (('Banana','Smelly','Anti-Gravity'),('Battery','Cyclopean','Glowing')): t+=' (added by us)'
            cells.append(t)
        alt=[]
        for (i,x),z in ALT.items():
            if i==ing:
                t=f'{x} → {z}'
                if (i,x,z) in need: t=f'**{t}**'; n2+=1
                alt.append(t)
        L=f"| {c[0]} | {c[1]} | {'; '.join(cells)} | {'; '.join(alt) or '-'} |"
    out.append(L)
sec='\n'.join(out)
def rep(t,old,new):
    assert t.count(old)==1,(t.count(old),old[:70]); return t.replace(old,new)
sec=rep(sec,'in case a swap has freed an effect name.','in case a swap has freed an effect name. Five swaps have a second result (last column of the table): it is used when the first result is already on the product at the start of the step, and two swaps that land on the same effect give it once.')
i=sec.index('Bold = the swap happens'); j=sec.index('may have changed some.',i)+len('may have changed some.')
sec=sec[:i]+f'Bold: without this swap at least one printed mix of 8b no longer comes out ({n1} of the {sum(len(v) for v in V1.values())} swaps, and {n2} of the {len(ALT)} second results: in an OG Kush mix of 172, Mega bean turns both Calming and Sneaky into Glowing). The rest rest on the one list, and later patches may have changed some.'+sec[j:]
i=sec.index('Of the five second results'); j=sec.index('is not known.',i)+len('is not known.')
sec=sec[:i]+'The second results are not first results: each of the five, used that way, would contradict a printed mix. When they apply is our reading; one printed mix supports it (Sneaky to Glowing), and none tests the other four.'+sec[j:]
s=s[:a]+sec+s[b:]
s=rep(s,'49 come out exactly by 8a; the four others are marked.','50 come out exactly by 8a; the three others are marked.')
s=rep(s,' [our run has Calming in place of Bright-Eyed and gives 161]','')
s=rep(s,'and two printed mixes do not come out with it)','one printed mix does not come out with it, and two name a wrong effect)')
open(p,'w',encoding='utf-8',newline='').write(s)
print('bold',n1,n2)
