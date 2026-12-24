import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from h import *
from strong import strong
import sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'sameboy-harness','python'))
from gbtools import unique_sheet
rom=sys.argv[1]; out=sys.argv[2]
p=H(rom=rom); g=p.g; strong(g, species_list=[6], moves=(int(sys.argv[3],16),0x21,0,0))
g.poke(0xD56F,0xFF); g.poke(0xD570,0xFF)
p.warp(25,3,6,5); g.press('U',2,10)
for i in range(200):
    g.press('A',3,10)
    if g.peek(0xCB14,2)==[3,0xE7]: break
print('battle at',i)
for i in range(30):
    g.poke(0xCB10,0); g.press('A',3,10)
g.rec('/tmp/dt'); 
for i in range(40):
    g.poke(0xCB10,0); g.press('A',3,20)
g.stop()
unique_sheet('/tmp/dt.rgb', out)
p.close()
