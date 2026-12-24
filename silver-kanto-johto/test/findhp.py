from h import *
from strong import strong
import re
p=H(); g=p.g; strong(g)
p.flag(0x0C8B, False)
p.warp(26,29,2,4); p.step('L'); g.wait(30)
for i in range(140):
    g.press('A',3,10)
    d=bytes(g.peek(0xC000,0x1000))+bytes(g.peek(0xD000,0x1000))
    h=[hex(0xC000+m.start()) for m in re.finditer(rb'\x64...\x03\xe7',d,re.S) if not 0xD9F0<=0xC000+m.start()<0xDB00]
    if len(h)>0: print(i,h); break
    if h and i%5==0: print(i,h)
p.close()
