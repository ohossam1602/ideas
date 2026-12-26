exec(open('tmp/chk.py',encoding='utf-8').read())
m=[r for r in R if re.search(r'music|musique|musik|música|музык|음악|音楽|音乐|BGM|müzik|muzyk|musica',r['text'],re.I)]
b=[r for r in R if re.search(r'bird|pájar|passar|oiseau|vogel|птиц|鳥|鸟|새소리|kuş',r['text'],re.I)]
ph=[r for r in R if re.search(r'el original|same (phrase|line|sound|voice)|repeating (phrase|line|voice|sound|noise)|frases|phrases|same things over',r['text'],re.I)]
print(len(m), len(b), [r['n'] for r in b], len(ph), [r['n'] for r in ph])
