from lib import *
import sys
rom,tag=sys.argv[1:3]
L=[('r39',1,13,1,(10,6)),('mansion',21,12,1,(7,4)),('lugia',3,65,1,(9,9)),('kiln',8,2,1,(8,5)),('park',3,15,1,(40,24)),('fuji',18,7,1,(6,4))]
for name,gp,mp,w,at in L:
    g=start(rom); go(g,gp,mp,w); g.wait(60)
    script(g,[0x3c,gp,mp,at[1],at[0],0x90]); g.wait(160)
    for f in range(3):
        g.shot(f'/tmp/s_{tag}_{name}_{f}.png'); g.wait(11)
    g.close()
