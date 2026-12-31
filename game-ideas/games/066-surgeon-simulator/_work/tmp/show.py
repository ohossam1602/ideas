import sys,re
sys.path.insert(0,'/home/claude/gmwork/games/066-surgeon-simulator/_work/tmp')
from cnt import R
for k in sys.argv[1:]:
    r=R[k]; print('##',k,r['date'][:10],r['language'],r['hours_then'],'|',re.sub(r'\s+',' ',r['text'])[:3800])
