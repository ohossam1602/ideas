exec(open('tmp/chk.py',encoding='utf-8').read())
for i in ['P288','P301']:
    print(i, N[i]['text'].replace('\n',' ')[:500])
for i in ['P19','P41']:
    print(i, N[i]['helpful'], N[i]['text'].replace('\n',' ')[:160])
