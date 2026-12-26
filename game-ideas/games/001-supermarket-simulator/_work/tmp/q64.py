exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r'violen|насили|暴力|폭력|şiddet|gewalt|violenc|weapon|kill(ing)? (people|customers)|hurt (people|customers)|bat(s)? (the |a )?(customer|people)|\bbate\b|бейсбол|\bбит(а|ой|у)\b|棒球|野球|방망이|バット|beysbol|beisbol|baseball|Schläger'
m=[(r['n'],r['date']) for r in R if r['kind']=='negative' and re.search(rx,r['text'],re.I)]
print(len(m), m)
for n,d in m:
    t=N[n]['text'].replace('\n',' '); mm=re.search(rx,t,re.I); print(n,'|',t[max(0,mm.start()-60):mm.end()+60])
