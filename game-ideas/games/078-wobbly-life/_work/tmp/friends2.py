import re,sys
sys.path.insert(0,'/home/user/gmwork/games/078-wobbly-life/_work/tmp')
from pos import P
A=re.compile(r"friend(?!l)|freind|\bfreund(?!lich)|\bamig[oa]|\bami\b|\bamis\b|\bpotes?\b|朋友|好友|友達|друз|друг(?!о)|arkada|kamar|přátel|přítel|przyjac|kumpl|친구|\bmates?\b|partner(?!grup)|wife|husband|spouse|girlfriend|boyfriend|\bSO\b and|novia|namorad|pareja|对象|女友|ragazzo|妹妹|brother|sister|bruder|schwester|irmã|cousin|counsin|sibling",re.I)
B=re.compile(r"multiplayer|co-?op\b|cooperativ|联机|多人|マルチ|mehrspieler",re.I)
a=[d['n'] for d in P if A.search(d['text'])]
b=[d['n'] for d in P if B.search(d['text']) and d['n'] not in set(a)]
print(len(a),'name friends, partner or siblings;',len(b),'more name only multiplayer/co-op')
