exec(open('tmp/chk.py',encoding='utf-8').read())
ids="P130 P165 P177 P186 P224 P239 P266 P267 P280 P288 P332 P373 P382 P392 P393 P435 P493 P506 P533 P535 P546 P554 P560 P561 P587 P589 P593 P616 P633 P648 P653 P670 P683 P689 P690 P706 P707 P741 P822 P850 P861 P871 P884 P921 P980 P990".split()
for i in ids:
    t=N[i]['text'].replace('\n',' ')
    m=re.search(r'work|job|shift|retail|market|cashier|supermerc|trabalh|trabaj|работ|上班|打工|工作|仕事|働|일|çalış|iş|prac|arbeit|travail|lavor',t,re.I)
    s=max(0,(m.start()-60) if m else 0)
    print(i, t[s:s+150])
