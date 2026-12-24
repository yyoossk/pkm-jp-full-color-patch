from h import *
from strong import strong
p=H(); g=p.g; strong(g, species_list=[113,6])
p.warp(21,4,17,22); g.press('U',2,10)
g.press('A',4,10)
for i in range(60):
    g.wait(6)
    if i%5==4: g.press('A',4,2)
for i in range(6): g.press('B',4,20)
p.snap()
g.press('A',4,10)
for i in range(60):
    g.wait(6); p.snap()
    if i%5==4: g.press('A',4,2)
p.sheet('om2.png',W=10); p.close()
