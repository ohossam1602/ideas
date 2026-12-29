import sys; sys.path.insert(0,'/home/claude/gmwork/games/093-dying-light/_work/tmp')
import os; os.chdir('/home/claude/gmwork/games/093-dying-light/_work/tmp')
from count import D,L
from collections import Counter
for s in 'NP':
    c=Counter(v[2] for v in D.values() if v[0]==s); print(s,sum(c.values()),c.most_common(12),len(c))
    y=Counter(v[1][:4] for v in D.values() if v[0]==s); print(sorted(y.items()))
print(list(D.items())[0])
