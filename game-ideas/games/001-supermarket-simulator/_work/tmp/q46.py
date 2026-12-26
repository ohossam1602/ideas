exec(open('tmp/chk.py',encoding='utf-8').read())
for i in ['N49','N71','N124','N682','N970','N1071','P14','P39','P49','P75','P93','P128','P162','P236','P260','P289','P442','P472','P478','P492','P727','P758','P773','P847','P894','P911','P510','P902']:
    t=N[i]['text'].replace('\n',' ')
    m=re.search(r'bird|pájar|passar|oiseau|vogel|птиц|鳥|鸟|새소리|kuş|same (phrase|line|sound|voice)|repeating|frases|phrases|same things over|el original',t,re.I)
    print(i,'|',t[max(0,m.start()-70):m.end()+70])
