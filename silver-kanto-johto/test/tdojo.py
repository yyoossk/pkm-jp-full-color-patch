from h import *
from strong import strong
p=H(); g=p.g; strong(g)
p.warp(25,3,4,5); g.press('U',2,10); p.snap()
for i in range(1800):
    g.press('A',3,10)
    if i%25==0: g.press('U',2,6)
    hp=g.peek(0xD0F1,4)
    if hp[2]|hp[3] and (hp[0]|hp[1])>1: g.poke(0xD0F1,0); g.poke(0xD0F2,1)
    if g.peek(0xCB14,2)==[3,0xE7]: g.poke(0xCB12,3); g.poke(0xCB13,0xE7); g.poke(0xCB10,0)
    p.snap(); p.ims=p.ims[-60:]
    if i>200 and p.pos()==(25,3,4,5) and i%50==0: pass
print(p.isflag(0x9D2), p.pos())
p.sheet('dojo.png',W=10); p.close()
