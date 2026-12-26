import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
themes={
 'repetition':r'repetit|repeat|same thing|over and over|again and again|samey|monoton|tedious|tedium|grind|chore|same hospital|start(ing)? over|from scratch',
 'boring':r'\bbor(ed|ing|edom)\b',
 'too easy':r'too easy|no challenge|can.?t (lose|fail)|cannot (lose|fail)|no (real )?difficulty|not challenging|too simple|plays itself|no consequence',
 'queue/AI':r'\bqueue|\bAI\b|path ?finding|pathing|stuck|\bGP\b',
 'bugs':r'\bbug|crash|glitch|corrupt|freez|lag\b|stutter|fps\b|save file|lost (my )?(save|progress)',
 'price/dlc':r'\bdlc|price|expensive|overpriced|\bcost',
 'waiting':r'\bwait(ing)?\b',
 'prestige':r'prestige|gold star|certificate|poster|award',
 'temperature':r'radiator|temperature|heating|heater|air ?con',
 'sandbox':r'sandbox|free ?play',
 'theme hospital':r'theme hospital|bullfrog|nostalg|childhood|spiritual successor',
 'humour':r'humou?r|funny|hilarious|laugh|joke|pun\b|puns\b|quirky|silly|whimsical|wit(ty)?\b',
 'radio/voice':r'radio|\bdj\b|\bdjs\b|announce|tannoy|intercom|\bPA\b|voice',
 'music':r'music|soundtrack',
 'addictive':r'addict|hours (fly|go|disappear|pass)|time flies|lose track|lost track|one more|can.?t stop|hours later',
 'relaxing':r'relax|chill|cozy|cosy|calm|stress|comfort|casual',
 'easy to learn':r'easy to (learn|pick|get|play|understand)|learning curve|tutorial|step by step|gradual',
 'graphics':r'graphic|art ?style|animation|cute|charming|charm\b|look(s)? (great|good|nice|lovely)|visual',
 'customise':r'decorat|customi|design|layout|build',
 'goals':r'goal|objective|\bstars?\b',
 'updates':r'update|patch|developer|devs\b',
 'depth/strategy':r'strateg|puzzle|optimi|efficien|management',
 'controller':r'controller|gamepad|steam deck',
 'staff':r'\bstaff|doctor|janitor|nurse',
 'patients die/ghost':r'ghost|die\b|dying|death|dead',
}
for kind in ('negative','positive'):
    rs=[r for r in rows if r['kind']==kind and r['language']=='english' and len(r['text'].split())>=8]
    print(kind,'english with 8+ words:',len(rs))
    for k,p in themes.items():
        c=[r for r in rs if re.search(p,r['text'],re.I)]
        print(f"  {k:20s} {len(c):4d}  {100*len(c)/len(rs):.0f}%")
