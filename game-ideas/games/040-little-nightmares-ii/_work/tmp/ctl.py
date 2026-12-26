import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('../reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in R if r['kind'].startswith('neg')]
pat=re.compile(r'control|keyboard|mouse|clunky|janky|jank|depth|perspective|camera|angle|jump|hitbox|precision|imprecise|input|操作|控制|手感|视角|纵深|键盘|判定|управлен|камер|прыж|ракурс|steuerung|kamera|sprung|sterowan|skok|jugabilidad|controles|câmera|camara|cámara|profundidad|profundidade|commandes|saut|caméra|kontrol|yön',re.I)
n=sum(1 for r in neg if pat.search(r['text']))
print(len(neg), n, '%.0f%%'%(100*n/len(neg)))
bug=re.compile(r'bug|glitch|crash|softlock|soft lock|stuck|broken|freez|disappear|not spawn|didn.t spawn|闪退|卡住|消失|баг|вылет|завис|no aparece|errores|bloqué|fehler',re.I)
m=sum(1 for r in neg if bug.search(r['text'])); print('bugs',m,'%.0f%%'%(100*m/len(neg)))
die=re.compile(r'die|dying|death|trial.and.error|retry|again and again|重复|反复|死|смерт|умира|muer|morr|mort|sterb',re.I)
k=sum(1 for r in neg if die.search(r['text'])); print('deaths',k,'%.0f%%'%(100*k/len(neg)))
