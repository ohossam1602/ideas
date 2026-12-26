exec(open('tmp/chk.py',encoding='utf-8').read())
print(list(N['N529'].keys()))
print({k:v for k,v in N['N529'].items() if k!='text'})
