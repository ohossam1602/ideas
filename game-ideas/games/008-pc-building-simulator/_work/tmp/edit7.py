import glob
def load(n):
    p=glob.glob(n+'-*.md')[0]; return p, open(p,encoding='utf-8',newline='').read()
def save(p,t): open(p,'w',encoding='utf-8',newline='').write(t)
def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:60]); return t.replace(a,b)
p,t=load('01')
t=rep(t,'- A case alone can only be sold through the slow auction.\n','''- A case alone can only be sold through the slow auction.

**Money rules as worked out by a player** (Steam guide "Earn Money Faster", updated 2021-10-11; see 12):

| Rule | Value |
|---|---|
| A used part is worth | one third of the new price (the data of 1.15.3 agree: 0.33 to 0.35) |
| A used part fitted into a customer's PC is billed at | 1.25 times that worth |
| A single part on PC Bay | 0.8 to 1.2 times that worth, by the day's market |
| A whole PC on PC Bay | +100 $ once it boots; after a finished 3DMark run its parts count 1.0 times (1,000 points) up to 3.0 times (10,000 points and more), so a strong tested machine fetches the price of new parts |
| Budget | ordinary jobs forgive 10 % over it; story budgets can be ignored unless written as a goal |

So the clever player keeps every part he takes out of a customer's PC (they are free stock), fits new parts to customers, and builds used parts into tested machines for sale.
''')
save(p,t)
p,t=load('03')
t=rep(t,'| Prices | change daily; curves in the Market program | Steam news 2018-11-28 |','| Prices | change daily; curves in the Market program | Steam news 2018-11-28 |\n| Value | used = one third of new; a bootable PC gets +100 $; a tested PC sells at 1.0 to 3.0 times its used-parts value, by 3DMark score from 1,000 to 10,000 | player guide "Earn Money Faster" (2021); the one third also in the parts data |')
save(p,t)
p,t=load('07')
t=rep(t,'3 cable, 4 tubes (greyed when it cannot be used), P power','3 cable, 4 piping (tubes of a water loop; greyed when it cannot be used), P power')
save(p,t)
p,t=load('00')
t=rep(t,'PEGI: no number found in the text of the PlayStation UK, Xbox and Nintendo store pages, PCGamingWiki or Wikipedia |','PEGI 3 (Switch, Nintendo UK store) |')
t=rep(t,'| PlayStation Store; Xbox store; Nintendo World Report; Namuwiki |','| PlayStation Store; Xbox store; Nintendo UK store; Nintendo World Report; Namuwiki |')
save(p,t)
print('ok')
