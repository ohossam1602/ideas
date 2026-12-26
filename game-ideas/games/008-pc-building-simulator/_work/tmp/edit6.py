import glob
def load(n):
    p=glob.glob(n+'-*.md')[0]; return p, open(p,encoding='utf-8',newline='').read()
def save(p,t): open(p,'w',encoding='utf-8',newline='').write(t)
def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:60]); return t.replace(a,b)
p,t=load('04')
t=rep(t,'| Dust | a brown-grey film with speckles over every surface, even the glass (`006`, `007-dusty-side-window-with-latches.jpg`) |','| Dust | a brown-grey film with speckles over every surface, even the glass (`006`, `007-dusty-side-window-with-latches.jpg`); seen from the open side, a whole case turns flat grey (`096-dust-blown-out-with-air-spray.jpg`) |')
t=rep(t,'patterned bean bag, blue slide | `056`, `057-irratech-bright-workshop.jpg`, `058-irratech-loft-with-slide.jpg`','patterned bean bag, blue slide; an open-plan room with a black wall of part shapes in purple, pink, orange and yellow | `056`, `057-irratech-bright-workshop.jpg`, `058-irratech-loft-with-slide.jpg`, `099-irratech-open-plan-with-tool-wall.jpg`')
save(p,t)
p,t=load('01')
t=rep(t,'| Dust | "Is it ok that it\'s so dusty?" (028) |','| Dust | "Is it ok that it\'s so dusty?" (028); the case looks grey (096) |')
save(p,t)
print('ok')
