import io,json,re
pos=neg=pp=pn=0
keys=None
for line in io.open("_work/reviews/raw.jsonl",encoding="utf-8"):
    r=json.loads(line)
    if keys is None: keys=list(r.keys())
    t=(r.get("review") or r.get("text") or "")
    up=str(r.get("kind","")).lower().startswith(("pos","up","+","p","rec"))
    if not t.strip(): continue
    hit=bool(re.search(r"controll?er|game ?pad|joystick|\bpad\b|геймпад|джойстик|manette|mando|手柄|패드",t,re.I))
    if up: pos+=1; pp+=hit
    else: neg+=1; pn+=hit
print(keys)
print("positive",pos,"mention pad",pp,"negative",neg,"mention pad",pn)
