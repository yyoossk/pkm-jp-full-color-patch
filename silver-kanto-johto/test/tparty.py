from h import *
from strong import strong
p=H(); g=p.g; strong(g, species_list=[137,131,6,74,25,130])
g.wait(10); g.press('S',4,60); g.press('A',4,90); p.snap(); g.wait(17); p.snap()
p.sheet('party.png',W=2); p.close()
