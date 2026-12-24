from h import *
from strong import strong
import sys
arr=int(sys.argv[1])
p=H(); g=p.g; strong(g, species_list=[123], lv=36)
g.poke(0xD9F0+8,0); g.poke(0xD9F0+9,0xB0); g.poke(0xD9F0+10,0x00)
g.poke(0xD5AA,1); g.poke(0xD5AB,0x20); g.poke(0xD5AC,5); g.poke(0xD5AD,0xFF)
v=g.peek(0xD773,1)[0]; g.poke(0xD773,(v|0x10) if arr else (v&~0x10))
p.warp(24,3,10,10); g.wait(30)
g.press('S',4,60); g.press('D',4,30); g.press('A',4,60); p.snap()
g.press('A',4,30); p.snap(); g.press('A',4,40); p.snap(); g.press('A',4,40); p.snap()
for i in range(70):
    g.wait(8); p.snap()
    if i%5==4: g.press('A',4,2)
print('species', g.peek(0xD9E9,1), g.peek(0xD9F0,1), 'lv', g.peek(0xD9F0+31,1))
p.sheet('evo%d.png'%arr,W=10); p.close()
