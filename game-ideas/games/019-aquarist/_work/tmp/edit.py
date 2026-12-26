import sys, io
def apply(path, pairs):
    raw = open(path, 'rb').read()
    crlf = b'\r\n' in raw
    t = raw.decode('utf-8').replace('\r\n', '\n')
    bad = [o[:70] for o, n in pairs if t.count(o) != 1]
    if bad:
        print('NOT WRITTEN', path, [(b, t.count(b)) for b in bad]); return
    for o, n in pairs:
        t = t.replace(o, n)
    if crlf: t = t.replace('\n', '\r\n')
    open(path, 'wb').write(t.encode('utf-8'))
    print('ok', path, len(pairs))
