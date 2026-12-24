from h import *
from strong import strong
import sys
doll=int(sys.argv[1])
p=H(); g=p.g; strong(g, species_list=[25])
if doll: g.poke(0xD5AA,1); g.poke(0xD5AB,0x25); g.poke(0xD5AC,1); g.poke(0xD5AD,0xFF)
import os
for f in os.environ.get('FL','').split(','):
    if f: p.flag(int(f,16),True)
p.warp(25,12,4,4); g.wait(30); g.press('U',2,10); p.snap()
g.press('A',4,4)
for i in range(70):
    g.wait(6); p.snap()
    if i%6==5: g.press('A',4,2)
print('items', g.peek(0xD5AA,4), 'tms', g.peek(0xD571,57).count(0))
p.sheet('cc%d.png'%doll,W=10); p.close()
