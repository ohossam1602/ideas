exec(open('tmp/chk.py',encoding='utf-8').read())
ids="P75 P135 P156 P238 P417 P475 P504 P526 P535 P543 P571 P590 P612 P658 P663 P678 P707 P708 P719 P741 P777 P793 P820 P824 P843 P852".split()
rx=r'\bbat\b|baseball|beat|hit|smack|whack|punch|club|bonk|bludgeon|taco|bâton|batte|bate|bát|palo|sopa|bit[ae]|бит[аоыуей]|дубин|удар|бью|бить|избить|отпизд|пизд|매|때|야구|방망이|棒|打|撞|殴|バット|叩|schlag|knüppel|pał|kij|bić|bij|sopa|dayak|döv|vur|golpe|pega|bater|porrad|paul|sfer|mazza|picchi|kepki|tongkat|pukul'
for i in ids:
    t=N[i]['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,'|',t[max(0,m.start()-45):m.end()+55] if m else 'NO MATCH: '+t[:200])
