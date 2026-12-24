from h import *
from strong import strong
import sys
y0=int(sys.argv[1]); out=sys.argv[2]
p=H(); g=p.g; strong(g)
p.flag(0x0C8B, False)
p.warp(26,29,y0,4); p.snap()
p.step('L'); g.wait(30); p.snap()
for i in range(2500):
    g.press('A',3,10)
    hp=g.peek(0xD0F1,4)
    if hp[2]|hp[3] and (hp[0]|hp[1])>1: g.poke(0xD0F1,0); g.poke(0xD0F2,1)
    if g.peek(0xCB14,2)==[3,0xE7]: g.poke(0xCB12,3); g.poke(0xCB13,0xE7); g.poke(0xCB10,0)
    p.snap(); p.ims=p.ims[-45:]
    if p.isflag(0x0C8B): break
print(i)
for k in range(30): g.wait(6); p.snap()
print(p.pos())
p.sheet(out,W=10); p.close()
