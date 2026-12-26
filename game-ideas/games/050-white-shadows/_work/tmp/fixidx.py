import io, sys
path = "images/index.md"
s = io.open(path, encoding="utf-8", newline="").read()
pairs = [
 ("far below figures pull carts around a bright round shaft", "far below figures work at machines around a bright round shaft"),
 ("Youglow cars race through a mirrored ball in a pyramid sign THUMBS UP FOR LIFE.", "A chain of dark cars in a cloud of steam leaves the mirrored ball at the middle of an angular, spoked sign THUMBS UP FOR LIFE."),
 ("The same hall seconds later: all arms are bent down and pick up eggs.", "The same hall: a long gantry arm with grippers that hold eggs reaches over the rows; Ravengirl on the chain ladder."),
 ("Second phase of the machine dance; up and down follow the beat of the Blue Danube.", "Another arm of the egg machine; the arms move to the Blue Danube (Gameswelt)."),
 ("A big rat with huge ears looks back over its shoulder while Ravengirl hangs in a beam of light between two gates; a wolf-faced lamp machine behind.", "Close in front a big rat with huge ears; further back Ravengirl is small in a beam of light between two upright frames, and behind them stands a machine with two lamp eyes."),
 ("Rats are the police: long ears, harness, battery lamp. The first time an enemy is seen close up.", "Rats are the police: long ears, harness, battery lamp. Seen this close, the enemy gets a body."),
 ("The wolf machine with top hat and four arms stands behind Ravengirl", "The wolf machine with top hat and several arms stands behind Ravengirl"),
 ("raven children with glowing eyes sit on tin pipes and laugh.", "raven children with glowing eyes watch from tin pipes."),
 ("compare with the hard-to-read traps of the show.", "compare with the hard-to-read traps of the show. The children laugh when she is hit (N373)."),
 ("puppets of rats with pitchforks and of sheep around a white bird woman", "small puppets of rats and sheep, some with pitchforks, around a white bird woman"),
 ("The only place where sheep appear with bodies.", "Sheep are met only as a puzzle head and as puppets like these."),
 ("on a flying machine with raven and wolf head", "on a flying machine, a bird's head at the top of its triangle"),
 ("with a crate of loudspeakers between lamps that look like jellyfish.", "with a cage of small round-fronted boxes (guess: loudspeakers) between lamps that look like jellyfish."),
 ("In 2020 white paint was the ware; in the finished game it became light (Brightglow, Youglow).", "In the 2020 announcement a coat of white paint was to protect against an epidemic (Worthplaying); the finished game sells light instead (Brightglow, Youglow)."),
 ("The hardest sign was taken out before release (Phenixx Gaming compared demo and final game); a lesson about how direct a theme may be.", "This sign is not in the finished game (Phenixx Gaming); a lesson about how direct a theme may be."),
 ("a round screen of light lines with the figure of a bird child.", "a round screen of light lines with a blurred white figure."),
 ("stand endless rows of stooping citizens, all alike.", "stand endless rows of identical hunched figures with beaks (guess: worker birds)."),
 ("on the left the light bath painting.", "on the left a painting of a pig in a shower of light (the light bath)."),
 ("Cannot be skipped and comes more than once.", "Adverts cannot be skipped (P225)."),
 ("(the makers call the figure Ravenmom)", "(most likely the Ravenmom named in the patch notes)"),
 ("The white is so bright that players complain about their eyes.", "The white is so bright that some players complain about their eyes."),
]
for old, new in pairs:
    n = s.count(old)
    if n != 1:
        print("COUNT", n, old[:70]); sys.exit(1)
    s = s.replace(old, new)
io.open(path, "w", encoding="utf-8", newline="").write(s)
print("replaced", len(pairs))
