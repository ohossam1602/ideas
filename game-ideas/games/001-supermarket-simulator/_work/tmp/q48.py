exec(open('tmp/chk.py',encoding='utf-8').read())
pos=[r for r in R if r['kind']=='positive']
rx=r"i (work|worked|am working|used to work|'ve worked)[^.!?\n]{0,50}(retail|supermarket|grocery|store|shop|cashier|walmart|tesco|aldi|lidl)|(work|working|job) (at|in) (a |an )?(retail|supermarket|grocery|store|shop)|as a cashier|my (retail|supermarket|grocery) job|в (магазине|супермаркете) работ|работаю (в|на) (магазин|супермаркет|касс)|работал (в|на) (магазин|супермаркет|касс)|在超市(上班|工作)|超市打工|収銀|レジ打ちの仕事|スーパーで働|コンビニで働|市场|marketde çalış|markette çalış|trabajo en (un|una) (super|tienda)|trabalho (num|em um) (mercado|supermercado)|je travaille (dans|en) (un |une )?(super|magasin)|im einzelhandel|arbeite im"
m=[r for r in pos if re.search(rx,r['text'],re.I)]
print(len(m), [r['n'] for r in m][:60])
