import json,re
B='/home/claude/gmwork/games/099-the-witness/_work/'
D=[json.loads(l) for l in open(B+'reviews/raw.jsonl')]
def c(rx,show=60,only=None):
    r=[(d['n'],m) for d in D if (m:=re.search(rx,d['text'],re.I))]
    print(rx,'N',sum(n[0]=='N' for n,_ in r),'P',sum(n[0]=='P' for n,_ in r))
    for n,m in r:
        t=re.sub(r'\s+',' ',m.string[max(0,m.start()-show):m.end()+show]); print('  ',n,t)
c(r'precious|kostbar|précieu|precioso|ценн\w* врем|宝贵|value (your|my|the player.?s) time|respects? (your|my|the player.?s) time',70)
c(r'invisible (wall|barrier)|unsichtbare W|mur invisible|murs invisibles|невидим\w+ стен|空气墙|見えない壁|보이지 않는 벽',60)
