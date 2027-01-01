import sys,random
exec(open('/home/claude/gmwork/games/043-visage/_work/tmp/check4/c.py').read().split("if __name__")[0])
def lst(key):
    for l in open(B+'notes.md',encoding='utf-8').read().split('## RECOUNT')[1].splitlines():
        if l.startswith('- '+key+':'): return set(re.sub(r'.*?\): ','',l,count=1).split())
S=lst('09-6')
mine="6 7 10 12 15 16 18 21 22 25 26 28 30 31 33 39 41 43 45 48 49 72 73 80 86 98 104 105 106 114 117 119 162 166 185 190 192 201 215 221 229 244 246 248 261 264 265 276 281 293 297 303 324 325 334 337 339 344 349 350 355 362 367 372 379 382 386 397 405 410 431 441 444 465 475 481 487 495 503 514 522 523 533 535 537 540 546 552 570 580 581 582 586 591 595 599 600 604 608 614 617 619 641 642 645 646 647 650 654 656 678 679 680 691 692 707 717 719 722 732 733 743 769 775 781 783 791 806 819 822 823 825 834 872 891 898 910 927 936 954 959 964 966 971 973 981 990".split()
print('mine',len(mine),'theirs',len(S),'both',len(S&set(mine)),'only theirs',sorted(S-set(mine),key=int),'only mine',sorted(set(mine)-S,key=int))
D=lst('08-1'); h=hits('p-dread',3,40,45)
rej=[x for x in h if x[0] not in D]; acc=[x for x in h if x[0] in D]
print('hits',len(h),'rejected',len(rej),'accepted not hit',len(D-set(n for n,_ in h)))
for n,w in rej: print('R',n,w)
random.seed(4)
for n,w in random.sample(acc,90): print('A',n,w)
