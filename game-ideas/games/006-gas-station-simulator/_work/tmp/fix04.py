import io,re,os,glob
p='04-art-and-look.md'
s=io.open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert a in s,a; s=s.replace(a,b,1)
sub('051, 054, 056 |','051, 055, 056 |')
sub('008, 009, 016, 055, 084 |','008, 009, 013, 016, 055 |')
sub('057, 060, 091 |','057, 055, 070 |')
sub('(006, 020, 051)','(006, 051)')
sub('with big hands and tools in the lower frame','with tools held in the lower frame')
sub('Loading art: flat two-tone poster with the logo of crossed nozzles (097, 098).','Loading art: a drawn poster of Dennis with the crossed-nozzle logo (097); promotional road art with the same logo (098).')
sub('| Workshop | Lift, tyre rack, tool trolley, outlined parts |','| Workshop | Lift, racks, tyre sign, outlined broken parts |')
names={os.path.basename(f)[:3]:os.path.basename(f) for f in glob.glob('images/*.jpg')}
def fn(lst):
    return ', '.join('`%s`' % names[n.strip()] for n in lst.split(','))
s=re.sub(r'files (\d{3}(?:, \d{3})*)\)',lambda m:'files '+fn(m.group(1))+')',s)
s=re.sub(r'\((\d{3}(?:, \d{3})*)\)',lambda m:'('+fn(m.group(1))+')',s)
s=re.sub(r'\| (\d{3}(?:, \d{3})*) \|',lambda m:'| '+fn(m.group(1))+' |',s)
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
print(len(set(re.findall(r'`(\d{3}-[a-z0-9-]+\.jpg)`',s))),'distinct pictures named')
print(re.findall(r'\b\d{3}\b(?![-0-9a-z])',s))
