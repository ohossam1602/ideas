import json,re
R={}
for l in open('/home/user/gmwork/games/098-superliminal/_work/reviews/raw.jsonl'):
    r=json.loads(l); R[r['n']]=re.sub(r'\s+',' ',r['text'])
Q=[('N439','后|behind'),('P22','门|door|dver|двер'),('N238','jump|прыг|跳|knee'),('P143','save|check'),('N133','collect|chapter|level'),('P297','regres|volver|atrás|anterior'),('P5','ホラー'),('N62','spook|jump'),('P878','挑战'),('P568','多人'),('P897','финал|титр|конц'),('N289','тен|shadow|影'),('P942','黑'),('N446','城堡'),('N333','load|Lade|carg'),('P792','level'),('N947','房子'),('P226','收集'),('N126','name|нач|start|every'),('N804','contra|sign|подпис|签'),('P886','radio'),('P70','radio|station'),('P45','müzik|soundtrack'),('P701','パズルゲームが'),('N130','4k|4K|bright'),('N495','VR'),('P463','960'),('P209','v-sync|launched'),('P951','текст|англ|sign|文'),('P959','англ|text|文|ingl'),('N178','alarm'),('P388','成就'),('P376','corridor'),('N586','Easter'),('P399','hard|bug|tear'),('N153','x'),('N151','umble'),('N152','umble'),('N681','x'),('P681','xbox'),('P22','реклам|реклама|commerc'),('N108','eye|white|白|цвет'),('N145','eye|white|白|цвет'),('N196','eye|white|白|цвет'),('N199','eye|white|白|цвет'),('P347','帧'),('N862','x'),('N555','x'),('P707','x'),('N205','exit|wyj|znak'),('P166','x'),('N41','end'),('P481','x'),('P732','Witness'),('N706','x'),('P96','lose|price'),('P718','x'),('P352','情绪'),('N770','loading'),('P866','voice'),('N609','x')]
for k,q in Q:
    t=R.get(k)
    if not t: print(k,'-'); continue
    m=[x.start() for x in re.finditer(q,t,re.I)][:2]
    print(k,'|',' // '.join(t[max(0,i-110):i+150] for i in m) if m else 'NO HIT: '+t[:160])
