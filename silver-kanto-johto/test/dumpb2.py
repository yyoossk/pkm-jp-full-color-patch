from h import *
from strong import strong
p=H(); g=p.g; strong(g)
p.flag(0x0C8B, False)
p.warp(26,29,2,4); p.step('L'); g.wait(30)
for i in range(400):
    g.press('A',3,10)
    d=bytes(g.peek(0xC000,0x2000))
    import re
    h=[hex(0xC000+m.start()) for m in re.finditer(rb'\x03\xe7',d) if not 0xD9F0<=0xC000+m.start()<0xDB00]
    if i%20==0: print(i,h[:12])
p.close()
