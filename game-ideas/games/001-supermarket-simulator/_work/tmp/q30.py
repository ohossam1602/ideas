exec(open('tmp/chk.py',encoding='utf-8').read())
neg=[r for r in R if r['kind']=='negative']
h=[r['hours_then'] for r in neg]
import statistics
print(statistics.median(h), sum(1 for x in h if x<=2), sum(1 for x in h if x<2), sum(1 for x in h if x>30), sum(1 for x in h if x>100))
pos=[r['hours_then'] for r in R if r['kind']=='positive']
print(statistics.median(pos))
dlc=[r for r in neg if re.search('dlc',r['text'],re.I)]; print('dlc',len(dlc))
post=[r for r in neg if r['date']>='2025-10-08']; print('neg since coop',len(post), 80/len(post))
pp=[r for r in R if r['kind']=='positive' and r['date']>='2025-10-08']; print('pos since coop',len(pp))
