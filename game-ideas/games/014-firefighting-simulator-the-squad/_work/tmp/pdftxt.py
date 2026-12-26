import re, zlib, sys
data = open(sys.argv[1], "rb").read()
streams = re.findall(rb"stream\r?\n(.*?)\r?\nendstream", data, re.S)
out = []
for s in streams:
    try:
        d = zlib.decompress(s)
    except Exception:
        continue
    if b"Tj" not in d and b"TJ" not in d:
        continue
    for block in re.findall(rb"\[(.*?)\]\s*TJ|\((.*?)(?<!\\)\)\s*Tj", d, re.S):
        a, b = block
        if a:
            out.append(b"".join(re.findall(rb"\((.*?)(?<!\\)\)", a, re.S)))
        else:
            out.append(b)
    out.append(b" ")
t = b"".join(out).decode("latin-1", "replace")
t = t.replace("\\(", "(").replace("\\)", ")")
print(len(t))
for w in ["Acclaim", "Crytek", "Far Cry", "Cry", "60 square", "15,000", "30 ", "first game", "Chronos", "veteran"]:
    for m in list(re.finditer(w, t, re.I))[:2]:
        print(f"[{w}] ...{t[max(0,m.start()-150):m.start()+200]}...")
