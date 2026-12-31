import json
wl=json.load(open("/home/claude/gmwork/games/069-gang-beasts/_work/tmp/wl.json"))
N={"L1":"08-2 laughter","L2":"08-1 friends","L3":"08-4 soft bodies","L4":"08-3 one room","L5":"08-5 stages","L6":"08-6 costumes","L7":"08-10 easy, deep","L8":"08-7 family","L9":"08-11 funny faults","L10":"08-12 sound","L11":"08-9 grab, throw","L12":"08-8 look","L13":"08-14 weak machines","L14":"08-13 climb, break","D1":"09-1 connection","D2":"09-4 lag","D3":"09-1 with friends","D4":"09-5 knock-outs, luck","D5":"09-5 worse after updates","D6":"09-2 controls","D7":"09-6 price","D8":"09-15 empty","D9":"09-11 too little","D10":"09-7 slow, abandoned","D11":"09-3 faults","D12":"09-8 menus, settings","D13":"09-10 no tutorial","D14":"09-16 climbing","D15":"09-17 others","D16":"09-9 pads, eight players","D17":"09-18 performance","D18":"09-20 language","D19":"09-14 alone","D20":"09-20 cross-play","D21":"09-12 pauses","D22":"09-19 camera","D23":"09-13 costumes"}
rows=[]
for k,h,raw,c,rx in sorted(wl,key=lambda x:(N[x[0]][:2],int(N[x[0]][3:5].strip()))):
    rows.append(f"| {N[k]} | {'negative' if h=='N' else 'positive'} | {raw} | {c} | `{rx.replace('|',' / ')}` |")
head=open("/home/claude/gmwork/games/069-gang-beasts/_work/tmp/12head.md").read()
open("/home/claude/gmwork/games/069-gang-beasts/12-sources.md","w").write(head.replace("@@ROWS@@","\n".join(rows)))
