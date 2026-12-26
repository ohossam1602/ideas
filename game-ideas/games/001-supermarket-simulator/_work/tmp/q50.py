exec(open('tmp/chk.py',encoding='utf-8').read())
notes=open('notes.md',encoding='utf-8').read().split('\n')
ids=[]
for ln in [137,145,152,159,169,179,188]:
    s=notes[ln-1]
    for m in re.finditer(r'(?:[Ww]ork after work joke|Same as my job joke: ~\d+ \(|Work joke ~\d+ \(|Job joke ~\d+ \(|work joke ~\d+ \()\s*\(?(P[\d,P\-]+)',s):
        grp=m.group(1)
        for tok in grp.split(','):
            tok=tok.strip().lstrip('P')
            if tok.isdigit(): ids.append('P'+tok)
ids=list(dict.fromkeys(ids))
print(len(ids), ids)
