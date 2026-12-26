import sys,io
sys.stdout.reconfigure(encoding='utf-8')
L=io.open('D:/Omar Games/games/002-schedule-i/_work/steam/news.md',encoding='utf-8').read().split('\n')
for a in sys.argv[1:]:
    n=int(a); h=n
    while h>1 and not L[h-1].startswith('### '): h-=1
    print(n,'|',L[h-1][4:90],'|',L[n-1][:420])
