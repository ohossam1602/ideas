exec(open('tmp/chk.py',encoding='utf-8').read())
for r in R:
    if re.search(r'i want my money|money back|geld zur|return.{0,20}change|change.{0,20}back', r['text'], re.I):
        t=r['text'].replace('\n',' '); m=re.search(r'i want my money|money back|geld zur|return.{0,20}change|change.{0,20}back',t,re.I)
        print(r['n'], r['date'], '|', t[max(0,m.start()-160):m.end()+60])
