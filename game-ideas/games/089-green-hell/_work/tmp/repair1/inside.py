# brings the words before each figure in inside.json up to the corrected sentences of 08 and 09; a figure is only taken over when the text already shows the counted one
import json,re,sys,os; sys.path.insert(0,os.getcwd()); import figures as F
G='../../../'; J=json.load(open('inside.json')); ok=left=0
for e in J:
    f,key,pre,v=e; t=open(G+f).read(); now=F.tok(re.match(r'\{(.*)\}','{'+key+'}'))
    if now==v and pre+v in t: continue
    rx=re.sub(r'\d+','\\\\d+',re.escape(pre))+re.escape(now)
    m=re.findall(rx,t)
    if len(m)==1: e[2]=m[0][:-len(now)]; e[3]=now; ok+=1
    else: left+=1; print('left',f,key,len(m),repr(pre))
json.dump(J,open('inside.json','w'),ensure_ascii=False); print('taken over',ok,'left',left)
