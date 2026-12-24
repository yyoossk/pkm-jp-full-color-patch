from h import *
import sys
ev=int(sys.argv[1],16)
p=H(); g=p.g
p.flag(ev, True)
p.warp(17,10,4,5); g.wait(30); g.press('U',2,10); p.snap()
g.press('A',4,4)
for i in range(60):
    g.wait(5); p.snap()
    if i%8==7: g.press('A',4,2)
p.sheet('imp.png',W=10); p.close()
