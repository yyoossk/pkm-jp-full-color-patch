from h import *
from strong import strong
import sys
rom=sys.argv[1] if len(sys.argv)>1 else ROM
# 9F nurse
p=H(rom=rom); g=p.g; strong(g)
g.poke(0xD9F0+34,0); g.poke(0xD9F0+35,5)   # HP 5
p.warp(26,31,15,3); p.snap(); g.press('U',2,10); p.snap()
g.press('A',4,20)
for i in range(70):
    g.wait(6); p.snap()
    if i%10==9: g.press('A',4,2)
print('hp',g.peek(0xD9F0+34,2))
p.sheet('s9.png',W=10); p.close()
