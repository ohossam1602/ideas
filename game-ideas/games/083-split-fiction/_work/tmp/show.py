import json,sys
R=json.load(open('/home/user/gmwork/games/083-split-fiction/_work/tmp/all.json'))
for k in sys.argv[1:]: print('=== ',k,R[k][0],'\n',R[k][1],'\n')
