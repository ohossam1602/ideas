import pathlib
def rep(f, old, new):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
F = "05-story-and-characters.md"
rep(F, "- **Looks:** thin, bearded, hanging by his arms in a wooden frame in the Nave (`088-agrippa-in-chains.jpg`).",
       "- **Looks:** starved to the bone, almost hairless, dark stains round the mouth, arms bound to a wooden frame in the Nave, a loincloth (`088-agrippa-in-chains.jpg`).")
rep(F, "\"people must die to save me\"; how to torture well;", "a note that people had to die to save the writer; how to torture well;")
rep(F, "The order comes from G and W; the exact wording of the papers was not found. The phrase in quotation marks above is our own short form, not a quote.",
       "The order comes from G and W; the exact wording of the papers was not found.")
rep(F, "- Press: GodisaGeek and Game Informer praised it;", "- Press: Game Informer praised the pacing of the reveals and TheXboxHub called story and atmosphere strong;")
