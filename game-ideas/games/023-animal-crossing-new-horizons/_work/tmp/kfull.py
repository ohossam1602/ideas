exec(open('kcode.py',encoding='utf-8').read().split("which=")[0])
for k,rid,v in items:
    if 'K%d'%k in sys.argv[2].split(','):
        t=re.sub(r'\s+',' ',v['text'])
        print('K%d(%s*, %s, id %s) %s'%(k,v['sc'].get('満足度'),v['date'],rid,t[int(sys.argv[3]):int(sys.argv[4])]))
