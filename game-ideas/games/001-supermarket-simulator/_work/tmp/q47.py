exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=90):
    t=N[i]['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,'|',t[max(0,m.start()-w):m.end()+w] if m else 'NO MATCH['+rx+']: '+t[:240])
around('P869','storyline|lore'); around('N165','every day',60)
for i in ['P643','P703','P705','P711']: around(i,'weather|holiday|season|天气|节日|погод|праздник|clima|météo|hava|mevsim|天気|イベント|snow|rain',60)
for i in ['N674','N1000']: around(i,'driver|conducteur|водител|운전|driverless|ドライバー|司机|without a driver|no one',60)
around('N670','bare bones',60); around('P707','100|cent|coin',120)
