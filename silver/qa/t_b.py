from lib import *
import sys
rom,tag=sys.argv[1:3]
g=start(rom); go(g,26,3,2); g.wait(30)
for k in 'DDLL': step(g,k)
g.wait(20); print('before pl',pos(g),'fw',fwpos(g))
script(g,[0x74,0,0,15, 0x77,16, 0x74,1,0,15, 0x90])
g.wait(200); g.shot(f'/tmp/b_{tag}_0.png')
print('after script pl',pos(g),'fw',fwpos(g), 'q',g.peek(0xd1ea,6))
for k in 'LLLDD': step(g,k)
g.wait(30); g.shot(f'/tmp/b_{tag}_1.png'); print('walk pl',pos(g),'fw',fwpos(g))
g.close()
