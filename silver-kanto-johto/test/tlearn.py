from h import *
from strong import strong
import sys
sys.path.insert(0,''+os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'tools')+'')
import jptext
rom=sys.argv[1]; out=sys.argv[2]; seq=sys.argv[3]
p=H(rom=rom); g=p.g; strong(g, species_list=[1], lv=9)
b=0xD9F0; g.poke(b+8,0); g.poke(b+9,0x02); g.poke(b+10,0x2F)
g.poke(0xD9F0+32,0x40)
nm=bytes(jptext.enc('フシギダネ'))[:5]+b'\x50'
[g.poke(0xDB34+i,b) for i,b in enumerate(nm)]
g.poke(0xD56F,0xFF); g.poke(0xD570,0xFF)
p.warp(24,3,10,5); g.wait(30)
for i in range(300):
    g.press('UD'[i%2],8,4)
    if g.peek(0xD0F3,2)!=[0,0] and g.peek(0xD0DF,1)!=[0]: break
g.wait(700); g.press('A',8,400)
g.poke(0xD0F1,0); g.poke(0xD0F2,1)
g.press('A',8,60); g.press('A',8,60)
# seq: 各文字 = ボタン（.＝待つ）、1文字ごとに 24 フレーム＋写真
import os
for ch in seq:
    if ch=='W':
        for k in range(400):
            g.press('A',4,0); t=0
            for q in range(15):
                g.wait(2); t=g.peek(0xC3A0+7*20+14,1)[0]
                if t==0x79: break
            if t==0x79: break
        print('stop',k,hex(t)); g.save_state(os.path.abspath('learn.st')); continue
    if ch!='.': g.press(ch,6,4)
    for k in range(3): g.wait(8); p.snap()
p.sheet(out,W=12); p.close()
