exec(open('tmp/chk.py',encoding='utf-8').read())
t=N['N583']['text'].replace('\n',' '); i=t.find('TCG Card Shop'); print(t[i:i+900])
t=N['N415']['text'].replace('\n',' '); 
for w in ['剥','開','パック','カード']:
    j=t.find(w); 
    if j>=0: print(w,':',t[max(0,j-200):j+120]); break
print(len(t))
