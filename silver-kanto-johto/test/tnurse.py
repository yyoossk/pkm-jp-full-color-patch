from h import *
from strong import strong
import sys
G,M=int(sys.argv[1]),int(sys.argv[2])
p=H(); g=p.g; strong(g, species_list=[25])
p.flag(0xB34); p.flag(0x44)
p.warp(G,M,3,3); g.wait(30); p.snap(); g.press('U',2,10)
# party mon1 HP: find via wPartyMon1HP
import re
g.press('A',4,4)
for i in range(70):
    g.wait(6); p.snap()
    if i%6==5: g.press('A',4,2)
p.sheet('nurse_%d_%d.png'%(G,M)); p.close()
