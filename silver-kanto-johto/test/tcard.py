from h import *
import sys
rom=sys.argv[1]; seq=sys.argv[2]; out=sys.argv[3]
p=H(rom=rom); g=p.g
g.poke(0xD56F,0xFF); g.poke(0xD570,0xFF)
p.warp(24,3,10,10); g.wait(60)
for ch in seq:
    if ch!='.': g.press(ch,4,30)
    else: g.wait(30)
    p.snap()
for i in range(6): g.wait(20); p.snap()
p.sheet(out,W=12); p.close()
