p='/home/user/gmwork/games/081-it-takes-two/01-gameplay.md'
s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('**size belt**: tiny, normal, giant | small he slips through pipes, big he lifts and presses; she reaches the switches that nobody can stand on | P362, P42; 056','**size belt**: becomes small or big | small he fits through a hole in the wall (N866); she walks where the pull of the earth is switched off and gets to the other side | P362, P42, P434; her glowing soles in 056')
r('**double**: leaves a copy of herself and jumps back to it','**double**: a copy of herself (P831: it travels in time; that she can change places with it is our guess)')
r('he raises a fallen bridge, she stands on the plate with her double and is on the other side at once','he raises a fallen bridge by winding time back (N560); she can be in two places, for example on a plate and on the way (guess)')
r('she waters him and the beds, cuts what is sick; he holds, blocks, lifts and shoots as a plant','he is the plant that helps, she the gardener who waters and cuts: "Cody was support for May\'s offensive" (P677); that her water starts his shapes is a guess')
r('sit on the other\'s shoulders with the magnets','stick to the other\'s back with the magnets')
r('they can also catch or throw each other','both can also pull each other')
r('Small enemies: wasps in the tree, toy guards and figures in the dungeon, infected plants and pests in the garden (P60, P753).','Small enemies: wasps in the tree (P42), toy guards in the castle (N126), pests and sick plants in the garden (P60, P939).')
r('- The pattern: watch the attack, jump or dash aside, the partner opens the weak spot, the other hits. In the next phase the floor gets smaller or the camera changes.','- The pattern: watch the attack, then jump to another platform or run to a safe spot; the time for it is short (P939). Then both use their gifts together. The camera can change, as in the last phase on the rope slide (P185).')
open(p,'w',encoding='utf-8').write(s)
