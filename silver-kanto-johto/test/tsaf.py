from h import *
import sys
p=H(); g=p.g
for target in (22, 6, 13):
    rh=g.peek(0xFF91,1)[0]; g.poke(0xD1D6,(target-rh)%24); g.wait(30)
    p.warp(26,88,10,10); g.wait(60); p.snap(); print(target, g.peek(0xFF96,1), g.peek(0xD149,1))
    p.warp(26,86,4,4); g.wait(60); p.snap()
p.sheet('saf.png',W=6); p.close()
