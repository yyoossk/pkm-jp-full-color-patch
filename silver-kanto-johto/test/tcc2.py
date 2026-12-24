from h import *
from strong import strong
import sys
mode=sys.argv[1]
p=H(); g=p.g; strong(g, species_list=[25,6])
g.poke(0xD9F0+4,0); g.poke(0xD9F0+5,0)
g.poke(0xD5AA,1); g.poke(0xD5AB,0x25); g.poke(0xD5AC,1); g.poke(0xD5AD,0xFF)
p.warp(25,12,4,4); g.wait(30); g.press('U',2,10)
def run(n, keys):
    g.press('A',4,4); k=0
    for i in range(n):
        g.wait(6); p.snap()
        if i%6==5:
            c=keys[k] if k<len(keys) else 'A'; k+=1; g.press(c,4,2)
if mode=='no':
    run(160, 'AAAAAAAAAAAAAAAAB')
else:
    run(230, 'A'*60)
    print('moves', g.peek(0xD9F2,4), 'items', g.peek(0xD5AA,4))
    for i in range(8): g.press('B',4,20)
    p.snap(); run(40,'A'*20)
    print('moves2', g.peek(0xD9F2,4))
p.ims=p.ims[-120:]
p.sheet('cc144_%s.png'%mode,W=10); p.close()
