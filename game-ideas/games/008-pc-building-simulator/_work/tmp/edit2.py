import sys,glob
sys.stdout.reconfigure(encoding='utf-8')
E=[
('05','"without noticing I began wanting to give him the best parts the budget allowed" (P439).','"without noticing I began wanting to give him the best parts the budget allowed" (P439, translated).'),
('08','"Crooks are made, not born": a Korean player\'s report of his first three hours (P859, translated).','"Crooks are made, not born" (translated): a Korean player\'s report of his first three hours (P859).'),
('01','"CPU needs thermal paste", "Ready to boot" (012).','"CPU needs thermal paste" (012), "Ready to boot" (027).'),
]
texts={}
for num,old,new in E:
    p=glob.glob(num+'-*.md')[0]
    if p not in texts: texts[p]=open(p,encoding='utf-8',newline='').read()
    c=texts[p].count(old)
    if c!=1: print('CHECK',num,c,old[:70])
    texts[p]=texts[p].replace(old,new)
for p,t in texts.items(): open(p,'w',encoding='utf-8',newline='').write(t)
