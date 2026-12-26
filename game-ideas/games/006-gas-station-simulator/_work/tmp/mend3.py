import io
def sub(p,a,b,n=1):
    s=io.open(p,encoding='utf-8').read()
    if s.count(a)<1: print('MISSING',p,a[:60]); return
    io.open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b,n)); print('ok',p[:2],a[:40])
sub('01-gameplay.md','4. Higher workshop levels add repair types (Vulgar Knight tips); level 5 doubles the parts shelves (guide 2619309799).','4. An unupgraded workshop already earns from scratches, wheels and mirrors; the final level (5) lets two cars be fixed at once (Vulgar Knight tips) and doubles the parts shelves (guide 2619309799).')
sub('02-content.md','| Higher levels add repair types (Vulgar Knight tips); level 5 doubles the parts shelves (guide 2619309799) |','| Scratches, wheels and mirrors from the start; level 5 fixes two cars at once (Vulgar Knight tips) and doubles the parts shelves (guide 2619309799) |')
