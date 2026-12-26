exec(open('tmp/chk.py',encoding='utf-8').read())
print(N['P356']['text'].replace('\n',' ')[:1400])
for r in R:
    if re.search(r'self.?check.{0,80}(10|ten|stuck)|самообслуж.{0,80}(10|десят)|1 in 10|one in ten|1 из 10|10人|十个|十分之一',r['text'],re.I): print(r['n'], r['text'][:0])
