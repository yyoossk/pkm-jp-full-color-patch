from h import *
from strong import strong
import sys
rom=sys.argv[1]; out=sys.argv[2]
p=H(rom=rom); g=p.g; strong(g, species_list=[int(sys.argv[3]) if len(sys.argv)>3 else 25], lv=5, moves=(0x56,0x21,0,0))
g.poke(0xD9F0+32,0x40)
sys.path.insert(0,''+os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'tools')+'')
import jptext
nm=jptext.enc('フシギダネ')
print(nm.hex())
[g.poke(0xDB34+i,b) for i,b in enumerate(bytes(nm)[:5]+b'\x50')]
g.poke(0xD56F,0xFF); g.poke(0xD570,0xFF)
g.poke(0xD5EF,1); g.poke(0xD5F0,0x01); g.poke(0xD5F1,9); g.poke(0xD5F2,0xFF)
p.warp(24,3,10,5); g.wait(30)
for i in range(300):
    g.press('UD'[i%2],8,4)
    if g.peek(0xD0F3,2)!=[0,0] and g.peek(0xD0DF,1)!=[0]: break
g.wait(700); g.press('A',8,400)
p.snap()
g.press('R',8,30); g.press('A',8,90); g.press('R',8,30); g.press('A',8,40); g.press('A',8,40)
for i in range(int(sys.argv[4]) if len(sys.argv)>4 else 110):
    g.wait(8); p.snap()
    if i in (40,70,100,130): g.press("A",8,4)
p.sheet(out,W=8); p.close()
