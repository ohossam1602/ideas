import re
S='''N251 +g|N719 +g +s|N99 +s|N892 +c fa|N45 +c|N398 +i|N335 +i|N173 pr|N113 pr|N448 pr|N19 -+c|N327 -+c|N798 -ga|N666 -bt|N735 -sk hy|N240 cd|N388 cd|N116 lg|N766 lg|N191 lg|N711 b3|N758 gu|N935 gu|N59 sl|N738 vo|N527 fa|N563 zu sn|P428 +s|P704 +c|P545 +i sh|P431 sh|P320 -+i|P67 -st|P94 -pr|P727 -ga|P633 -oc|P603 sk|P804 -+c|P884 -+c|P854 -+c|P635 -+c|P519 +f'''
B='/home/claude/run/game-ideas/games/105-stray/_work/tmp/check1/g2/_work/tmp/r2/'
E=[(x.split()[0],x.split()[1:]) for x in S.split('|')]
if __name__=='__main__':
  for f in('codes-neg.tsv','codes-pos.tsv'):
    L=[l.rstrip('\n').split('\t') for l in open(B+f)]; D=dict((a,i) for i,(a,b) in enumerate(L))
    for n,cs in E:
        if n not in D: continue
        c=L[D[n]][1].split(); o=' '.join(c)
        for x in cs:
            if x.startswith('-'):
                assert x[1:] in c,(n,x); c.remove(x[1:])
            else:
                (c.append(x) if x not in c else print("HAS",n,x,o))
        if not c: c=['0']
        L[D[n]][1]=' '.join(c); print(n,'|',o,'|',L[D[n]][1])
    open(B+f,'w').write(''.join('\t'.join(x)+'\n' for x in L))
