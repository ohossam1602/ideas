import json,re
R=[json.loads(l) for l in open(r'D:/Omar Games/games/042-limbo/_work/reviews/raw.jsonl',encoding='utf-8')]
R=[d for d in R if d.get('text') and len(re.sub(r'\W','',d['text']))>0]
neg=[d for d in R if d['kind']=='negative']; pos=[d for d in R if d['kind']=='positive']
print('texts',len(neg),len(pos), 'languages',len(set(d['language'] for d in R)))
def cnt(pat,S):
    p=re.compile(pat,re.I); return sum(1 for d in S if p.search(d['text']))
spider=r'spider|蜘蛛|паук|паук|ara[ñn]a|aranha|örümcek|ör[uü]mce|거미|クモ|蜘|spinne|araign|ragno|pająk|pajak'
print('spider all',cnt(spider,R),'pos',cnt(spider,pos),'neg',cnt(spider,neg))
for name,p in [('INSIDE',r'\bINSIDE\b'),('Little Nightmares',r'little nightmares|小小梦魇|маленькие кошмары|маленьких кошмар'),('Braid',r'\bbraid\b|时空幻境'),('Portal',r'\bportal\b|传送门'),('Dark Souls',r'dark souls|黑暗之魂|黑魂'),('Super Meat Boy',r'super meat boy|meat boy'),('Celeste',r'\bceleste\b|蔚蓝'),('Hollow Knight',r'hollow knight|空洞骑士'),('Another World',r'another world|outer world'),('Cuphead',r'cuphead|茶杯头'),('Trine',r'\btrine\b|三位一体'),('Ori',r'\bori\b'),('GRIS',r'\bgris\b'),('Closure',r'\bclosure\b'),('Monochroma',r'monochroma\b')]:
    S=R
    pat=re.compile(p, 0 if name in ('INSIDE','GRIS','Closure') else re.I)
    if name=='INSIDE': pat=re.compile(r'\bINSIDE\b|\bInside\b|《inside》|inside（')
    if name=='GRIS': pat=re.compile(r'\bGRIS\b|\bGris\b')
    if name=='Closure': pat=re.compile(r'\bClosure\b|\bCLOSURE\b')
    print(name, sum(1 for d in S if pat.search(d['text'])))
