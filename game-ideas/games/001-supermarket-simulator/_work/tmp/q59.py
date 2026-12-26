exec(open('tmp/chk.py',encoding='utf-8').read())
for i in ['N343','N636','N774','P417','P571','P678','P238']:
    t=N[i]['text'].replace('\n',' ')
    m=re.search(r'\bbat|baseball|бит|дубин|kij|bejsbol|棒|打|hit|beat|殴|sopa|小偷',t,re.I)
    print(i,'|',t[max(0,m.start()-60):m.end()+60] if m else t[:120])
