from h import *
import sys
p=H(); g=p.g
g.poke(0xD570,int(sys.argv[1],16))
v=g.peek(0xD773,1)[0]; g.poke(0xD773,v&~0x10)
g.press('S',4,60)
for k in range(2): g.press('D',8,30)
p.snap(); g.press('A',8,120); p.snap()
for k in range(3):
    g.press('A',8,90); p.snap()
p.sheet('tc_%s.png'%sys.argv[1],W=5); p.close()
