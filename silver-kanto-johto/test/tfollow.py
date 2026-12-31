from h import *
from strong import strong
import sys
rom=sys.argv[1]; sp=int(sys.argv[2]); out=sys.argv[3]
p=H(rom=rom); g=p.g; strong(g, species_list=[sp])
p.warp(24,3,10,10); g.wait(60)
for d in 'RRRDDDLLLUUU':
    g.down(d); g.wait(16); g.up(d); g.wait(4); p.snap()
p.sheet(out,W=12); p.close()
