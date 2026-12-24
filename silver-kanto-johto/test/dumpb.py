from h import *
from strong import strong
p=H(); g=p.g; strong(g)
p.flag(0x0C8B, False)
p.warp(26,29,2,4); p.step('L'); g.wait(30)
for i in range(110): g.press('A',3,10)
d=g.peek(0xD000,0x200)
for r in range(0,0x200,16): print(hex(0xD000+r), bytes(d[r:r+16]).hex())
p.snap(); p.sheet('db.png',W=1); p.close()
