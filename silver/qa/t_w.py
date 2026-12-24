from lib import *
import sys
rom=sys.argv[1]
g=start(rom); go(g,26,3,2); g.wait(30)
wild(g,129,5)
for i in range(8):
    g.wait(30); print(g.pc(), g.peek(0xd151,3), g.peek(0xd108))
g.shot('/tmp/w.png'); g.close()
