from h import *
from strong import strong
p=H(); g=p.g; strong(g, species_list=[25])
g.poke(0xD5AA,1); g.poke(0xD5AB,0x25); g.poke(0xD5AC,1); g.poke(0xD5AD,0xFF)
p.warp(25,12,4,4); g.wait(30); g.press('U',2,10)
g.cmd('watch d140 64'); g.cmd('wmark go')
g.press('A',4,4)
for i in range(40):
    g.wait(10)
    if i%4==3: g.press('A',4,2)
g.cmd('wflush'); g.sync(); p.close()
