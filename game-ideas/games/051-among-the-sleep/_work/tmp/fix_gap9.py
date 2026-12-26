p='D:/Omar Games/checks/051-1.md'
t=open(p,encoding='utf-8').read()
old="Right: one player found no keys at all; two others found a needed key unbound (the closets cannot be finished without throwing), with the same fix in the key settings (`raw.jsonl`)."
new="Right: one player found no keys at all; two others found a needed key unbound (N827: throwing, which the closet level needs for the moon and star keys, see 02). That is the fault a designer must hear about (`raw.jsonl`)."
assert old in t
open(p,'w',encoding='utf-8').write(t.replace(old,new))
