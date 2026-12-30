import json,re
L=[json.loads(l) for l in open('/home/claude/gmwork/games/080-pummel-party/_work/reviews/raw.jsonl')]
S={
'perf N':(r"fps|frame ?(rate|drop)|掉帧|优化|optimi[sz]|otimiz|stutter|freezer|pesado|显卡|1080ti",'N',"11 28 33 114 162 190 197 221 222 310 312 500 517 555 580 599 717 725 815 881"),
'look N':(r"ugly|丑|feio|некрас|не приятная в графике|graphics|gráficos|grafiki|画面|美术|visuals?\b|art direction|art assets|character design|low-poly|безлик",'N',"46 76 132 341 448 514 576 617 629 668 670 674 681 711 732 779 786 839 877 882 968 984"),
'awards N':(r"结算|random trophies|pummel awards|end of game awards|al final de la partida|结尾给奖励|в конце|after the game",'N',"150 196 296 631 656 754 813 828 939 942 984"),
'bots P':(r"\bbots?\b|\bAI\b|机器人|人机|电脑|ботами|ботов",'P',"52 60 61 92 99 121 153 181 212 219 308 320 336 391 402 410 421 483 536 547 549 561 574 638 653 667 678 680 700 727 730 854 914 984 986"),
}
for k,(p,s,l) in S.items():
    R=re.compile(p,re.I);w={int(x) for x in l.split()}
    h={int(r['n'][1:]) for r in L if r['n'][0]==s and R.search(r['text'])}
    print(k,'raw',len(h),'result',len(w),'false',sorted(h-w),'by reading',sorted(w-h))
