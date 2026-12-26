p='D:/Omar Games/checks/051-1.md'
t=open(p,encoding='utf-8').read()
gap="""9. **07-controls-and-interface.md, "1. The controls", "Trap at the first start": wrong, and it hides the real fault.** "two players (2019, 2025) found no keys assigned at all". Only P390 (2019) says that. The 2025 review (N827, Russian) says the key for throwing has no binding, and N682 (2021, Japanese) that a key needed for the story has none. Right: one player found no keys at all; two others found a needed key unbound (the closets cannot be finished without throwing), with the same fix in the key settings (`raw.jsonl`).

"""
t=t.replace("GAPS: 8","GAPS: 9",1).replace("## Ten facts",gap+"## Ten facts",1)
open(p,'w',encoding='utf-8').write(t)
