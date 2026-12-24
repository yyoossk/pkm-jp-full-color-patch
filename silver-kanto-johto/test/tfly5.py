from h import *
import sys
rom=sys.argv[1]; sp=int(sys.argv[2])
p=H(rom=rom); g=p.g
g.poke(0xD9E8,1); g.poke(0xD9E9,sp); g.poke(0xD9EA,0xFF)
g.poke(0xD9F0,sp); g.poke(0xD9F0+2,0x13); g.poke(0xD9F0+31,30)
for k,v in ((34,80),(36,80)): g.poke(0xD9F0+k,0); g.poke(0xD9F0+k+1,v)
g.poke(0xD56F,0xFF); g.poke(0xD570,0xFF)
p.warp(24,3,10,10); g.wait(60)
g.press('S',4,40); g.press('A',4,60); g.press('A',4,40); g.press('A',4,90)
g.press('A',4,2)
for k in range(3):
    g.cmd('untilpc 4fa2')
    while True:
        l=g.line()
        if l.startswith('END'): print(l); break
        last=l
    print(last, g.pc(), g.peek(0xD143,1), bytes(g.peek(0xC5BD,1)).hex())
    g.wait(1)
p.close()
