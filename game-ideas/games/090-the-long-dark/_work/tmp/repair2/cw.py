exec(open('/home/claude/run/game-ideas/games/090-the-long-dark/_work/tmp/repair2/ws.py').read())
import sys
L=sys.argv[1].split()
rx=r"aurora|northern light|blizzard|weather|snowstorm|полярн|северн\w+ сияни|метел|вьюг|вьюж|погод|极光|暴风雪|天气|风雪|kar fırtına|hava koş|wetter|schneesturm|polarlicht|météo|aurore|clima\b|tormenta|tempestade|オーロラ|吹雪|天候|눈보라|오로라|날씨"
for n in L:
    t=R[n]['text'];m=[];last=-999
    for x in re.finditer(rx,t,re.I):
        if x.start()-last>220: m.append(x);last=x.start()
    print(n,' … '.join(re.sub(r'\s+',' ',t[max(0,x.start()-130):x.end()+130]) for x in m[:2]))
