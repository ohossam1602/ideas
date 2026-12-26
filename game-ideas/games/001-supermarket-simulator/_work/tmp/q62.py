exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=150):
    t=N[i]['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,'|',t[max(0,m.start()-w):m.end()+w] if m else t[:300])
around('P128','trabalh|atendimento'); around('P160','worked',100); around('P165','cashier',120); around('P239','trabalh|mercado',120)
around('P493','travail',120); around('P535','働',80); around('P933','вспомн',140); around('P72','バイト|働いて|勤め|仕事',110); around('P266','manager',80); around('P19','work',50)
