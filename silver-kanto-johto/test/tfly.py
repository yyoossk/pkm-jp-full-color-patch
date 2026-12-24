from h import *
import sys
rom=sys.argv[1]; out=sys.argv[2]
p=H(rom=rom); g=p.g
sp=137
g.poke(0xD9E8,1); g.poke(0xD9E9,sp); g.poke(0xD9EA,0xFF)
g.poke(0xD9F0,sp); g.poke(0xD9F0+2,0x13); g.poke(0xD9F0+31,30)
for k,v in ((34,80),(36,80)): g.poke(0xD9F0+k,0); g.poke(0xD9F0+k+1,v)
g.poke(0xD56F,0xFF); g.poke(0xD570,0xFF)
for a in range(0xDA6A-0x20,0xDA6A+8): pass
p.warp(24,3,10,10)   # some route
g.wait(60)
g.press('S',4,40); p.snap()
g.press('A',4,60); p.snap()
g.press('A',4,40); p.snap()
g.press('A',4,90); p.snap()
for i in range(6): g.wait(20); p.snap()
g.press('B',4,60); p.snap()
p.sheet(out,W=6); p.close()
