p='D:/Omar Games/checks/051-1.md'
t=open(p,encoding='utf-8').read()
old="(word search in `_work/reviews/raw.jsonl`, each read), 7 are from those weeks (N278 to N295, to 9 November)"
new="(word search in `_work/reviews/raw.jsonl`, sorted by hand), 7 are from those weeks (N278, N279, N280, N283, N284, N285, N295)"
assert old in t
open(p,'w',encoding='utf-8').write(t.replace(old,new))
