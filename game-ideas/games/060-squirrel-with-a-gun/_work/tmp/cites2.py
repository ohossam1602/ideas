import json,re
R={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R[r['n']]=(r.get('text','').replace('\n',' '),r.get('hours_total'),r.get('date'))
def show(i,keys,w=110):
    t,h,d=R.get(i,('(missing)',0,''))
    m=re.search(keys,t,re.I) if keys else None
    if m: print(i,h,d,'|',t[max(0,m.start()-w):m.end()+w])
    else: print(i,h,d,'| NOMATCH |',t[:2*w+60])
for spec in [("N27","shift|throw|run"),("P505","shift"),("P73","mouse|controller|pad"),("P53","button|hint|prompt"),
 ("P608","car|call|pause|menu"),("P244","photo|cut ?scene|paus"),("P661","menu|design|ui"),("N591","mouse|menu|window"),
 ("P826","save|quit|reset|unlocked"),("N421","sensitiv"),("N397","shadow|land|accessib"),("N409","line|land|jump|fps|space"),
 ("P189","key|rebind|remap"),("N235","motion|sick|nause|blur|field"),("P91","grand|grand-p|pépé|mémé|papi|mamie|déambul"),
 ("P670","hour|heure|long|short|collect|boring|bore|enough"),("P470","scream|cri|yell|crash|end"),("N256","voice|sound|audio|grunt"),
 ("N371","hour|half|boring|bore"),("N405","hour|bore|dull|laugh"),("P69","music|restart|stop"),("P615","music|bug|start|scream")]:
    show(spec[0],spec[1])
