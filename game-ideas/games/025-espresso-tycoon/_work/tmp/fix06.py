p='06-sound-and-music.md'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('It was added to the page as an AI disclosure; one early reviewer complained that it was missing at first (N98).','One reviewer wrote that nothing on the store page had warned him (N98).')
r('- Much the same in every country; a Polish player wants each place to follow its own musical tradition (P839). "France has NOT ONE French Riviera or any French" music, wrote another (N6).',
  '- Much the same in every country; a Polish player wants each place to follow its own musical tradition (P839). "France has NOT ONE French Rivera or any French music tracks," wrote another, who also missed any subway or Brazilian sound in Sao Paulo and compared New York and Paris to elevator music with a siren far off (N6, June 2023).')
r('| Cricket chirping | At night or outdoors |','| Cricket chirping | Not stated |')
r('| Cash register | On a sale | Made more pleasant in Update 2; one early player found the till tiring |','| Cash register | On a sale | An early player found it tiring and wanted it gone (June 2023); Update 2 made it more pleasant |')
open(p,'w',encoding='utf-8').write(s)
