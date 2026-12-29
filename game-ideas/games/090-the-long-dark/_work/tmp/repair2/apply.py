B='/home/claude/run/game-ideas/games/090-the-long-dark/_work/tmp/'
A={'+z':'7 45 62 98 214 263 273 280 296 404 428 482 507 525 668 698 725 841 880 926 949 989 996',
'+r':'30 41 95 128 176 184 252 632 923','+x':'58 121 210 255 296 403 404 449 506 592 698 739 902 967 968',
'+e':'30 53 90 124 130 232 274 362 382 403 449 457 530 531 546 668 674 727 760 764 841 925 959',
'+d':'53 361 436 441 449 478 501 740','+u':'123 354','+E':'2 44 333',
'+w':'39 66 79 80 90 113 143 146 162 169 180 181 208 220 252 271 274 286 340 343 348 362 376 415 423 428 429 433 449 453 465 468 478 479 494 504 505 506 532 551 565 572 589 592 604 609 634 636 641 644 660 697 698 701 735 738 756 759 769 786 788 792 795 805 815 822 827 828 840 854 858 866 873 880 881 894 900 903 913 922 923 933 936 949 958 971 972 977 983 989 995 61 177 325 385 403 561',
'dv':'252 479 533 669 680 739 791 799 816 829 844 899 936'}
ch=[('P'+n,'+'+c) for c,l in A.items() for n in l.split()]
ch+=[('N882','-dv'),('N295','+wk'),('N574','+wk'),('N975','+wk'),('N809','+wg'),('N457','+pr'),('N205','+rl'),('N420','+ur'),('N584','+ft')]
L={}
for f in('neg','pos'):
    rows=[l.rstrip('\n').split('\t') for l in open(B+f'repair2/codes-{f}.before.tsv')]
    for r in rows: r[1]=r[1].split()
    D={r[0]:r for r in rows}
    for n,c in ch:
        if n not in D: continue
        s,c=c[0],c[1:]
        if s=='+':
            if c in D[n][1]: print('already',n,c); continue
            D[n][1]=[x for x in D[n][1] if x!='0']+[c]
        else: D[n][1].remove(c)
        L[n,c]=s
    open(B+f'r2/codes-{f}.tsv','w').write(''.join(r[0]+'\t'+' '.join(r[1])+'\n' for r in rows))
print(len(L))
out='| review | codes |\n|---|---|\n'
import collections
g=collections.defaultdict(list)
for (n,c),s in L.items(): g[s+c].append(n)
open(B+'repair2/codes-changed.md','w').write('\n'.join(f'- `{c}`: {" ".join(v)}' for c,v in g.items())+'\n')
