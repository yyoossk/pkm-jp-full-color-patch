from h import *
import sys
rom=sys.argv[1]; sp=int(sys.argv[2]); out=sys.argv[3]; shiny=len(sys.argv)>4
p=H(rom=rom); g=p.g
g.poke(0xD9E8,1); g.poke(0xD9E9,sp); g.poke(0xD9EA,0xFF)
g.poke(0xD9F0,sp); g.poke(0xD9F0+2,0x13); g.poke(0xD9F0+31,30)
if shiny: g.poke(0xD9F0+21,0xEA); g.poke(0xD9F0+22,0xAA)
for k,v in ((34,80),(36,80)): g.poke(0xD9F0+k,0); g.poke(0xD9F0+k+1,v)
g.poke(0xD56F,0xFF); g.poke(0xD570,0xFF)
p.warp(24,3,10,10); g.wait(90); p.snap()
g.press('S',4,40); g.press('A',4,60); g.press('A',4,40); g.press('A',4,90)
g.press('A',4,2)
for i in range(70): g.wait(3); p.snap()
for i in range(30): g.wait(10); p.snap()
p.sheet(out,W=10); p.close()
