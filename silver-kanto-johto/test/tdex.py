from h import *
from strong import strong
import sys
arr=int(sys.argv[1]); sp=int(sys.argv[2])
p=H(); g=p.g; strong(g, species_list=[25])
for i in range(32): g.poke(0xDB78+i,0xFF); g.poke(0xDB98+i,0xFF)
w=g.peek(0xD564,1)[0]; g.poke(0xD564,w|1)
v=g.peek(0xD773,1)[0]; v=(v|0x10) if arr else (v&~0x10); g.poke(0xD773,v)
g.wait(10)
g.press('S',4,60); g.press('A',6,150); p.snap()
n=sp-1
for i in range(n//7): g.press('R',2,8)
for i in range(n%7): g.press('D',2,8)
g.wait(30); p.snap()
g.press('A',4,120); p.snap()
key=sys.argv[3] if len(sys.argv)>3 else 'A'
for k in range(4):
    g.press(key,4,90); p.snap()
p.sheet('dex%d_%d.png'%(arr,sp),W=8); p.close()
