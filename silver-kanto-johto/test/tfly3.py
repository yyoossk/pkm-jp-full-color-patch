from h import *
import sys
rom=sys.argv[1]
p=H(rom=rom); g=p.g
sp=6
g.poke(0xD9E8,1); g.poke(0xD9E9,sp); g.poke(0xD9EA,0xFF)
g.poke(0xD9F0,sp); g.poke(0xD9F0+2,0x13); g.poke(0xD9F0+31,30)
for k,v in ((34,80),(36,80)): g.poke(0xD9F0+k,0); g.poke(0xD9F0+k+1,v)
g.poke(0xD56F,0xFF); g.poke(0xD570,0xFF)
p.warp(24,3,10,10); g.wait(60)
g.press('S',4,40); g.press('A',4,60); g.press('A',4,40); g.press('A',4,90)
print('map vram18', bytes(g.vpeek(0,0x8180,64)).hex())
o=g.oam(); print('map oam', o[:48].hex())
g.press('A',4,2); g.wait(80)
print('fly vram8c', bytes(g.vpeek(0,0x88C0,64)).hex())
print('fly vram84', bytes(g.vpeek(0,0x8840,64)).hex())
o=g.oam(); print('fly oam', o[:48].hex())
print(g.pals())
r=open(rom,'rb').read(); idx=136; m=(0x57+idx//42)*0x4000+(idx%42)*384
print('rom mask', r[m:m+64].hex())
p.close()
