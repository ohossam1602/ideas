exec(open('tmp/chk.py',encoding='utf-8').read())
for i in ['N345','N460','N489','N664','N636']:
    t=N[i]['text'].replace('\n',' ')
    m=re.search(r'\bbat|baseball|бит|дубин|hit|beat|weapon|violen|mafia',t,re.I)
    print(i,'|',t[max(0,m.start()-200):m.end()+150] if m else t[:120])
