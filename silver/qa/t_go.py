from lib import *
import sys
rom,tag=sys.argv[1:3]
g=start(rom); go(g,26,3,2)
for i in range(6):
    g.wait(10); print(i,pos(g),fwpos(g),g.peek(0xd151,3),g.pc())
g.shot(f'/tmp/go_{tag}.png'); g.close()
