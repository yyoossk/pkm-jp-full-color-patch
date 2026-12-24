from lib import *
import sys
rom,tag=sys.argv[1:3]
L=[('r39',1,13,1),('barn',1,10,1),('lake',9,6,2),('rkt',3,42,1),('gate',11,21,1),('verm',12,3,2),('park',3,15,1),('celadon',21,4,1)]
for name,gp,mp,w in L:
    g=start(rom); go(g,gp,mp,w); g.wait(90)
    objs=[g.peek(0xd438+16*i,4) for i in range(16)]
    print(name, pos(g), [ (o[1],o[3]-4,o[2]-4) for o in objs if o[1]])
    print('  used',g.peek(0xd04f,24))
    g.shot(f'/tmp/f_{tag}_{name}.png'); g.close()
