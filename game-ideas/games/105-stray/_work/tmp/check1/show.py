import json,sys,re
B='/home/claude/run/game-ideas/games/105-stray/_work/tmp/check1/'; H=B+'g/_work/tmp/r2/'
C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+f): n,c=l.rstrip('\n').split('\t'); C[n]=c
for n in sys.argv[1:]: print(n,C[n])
