import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from h import *
from strong import strong
import sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'sameboy-harness','python'))
from gbtools import frames
from PIL import Image
rom=sys.argv[1]; out=sys.argv[2]
p=H(rom=rom); g=p.g; strong(g, species_list=[25,6])
g.poke(0xD9F0+32,0x40); g.poke(0xD9F0+48+32,0x08)
# items: まひなおし 0x0B? 
g.poke(0xD5AA,2); g.poke(0xD5AB,0x0D); g.poke(0xD5AC,5); g.poke(0xD5AD,0x09); g.poke(0xD5AE,5); g.poke(0xD5AF,0xFF)
g.wait(10)
g.press('S',8,60); g.press('D',8,30); g.press('A',8,90); p.snap()
g.press('A',8,40); p.snap(); g.press('A',8,60); p.snap()
g.rec('/tmp/cure')
g.press('A',8,120)
g.stop()
fr=frames('/tmp/cure.rgb')
idx=[i for i in range(1,len(fr)) if (fr[i]!=fr[i-1]).any()]
print(len(fr), idx[:40])
sel=idx[:24]
im=Image.new('RGB',(8*160,3*144))
for k,i in enumerate(sel): im.paste(Image.fromarray(fr[i]),((k%8)*160,(k//8)*144))
im.save(out)
p.sheet('cure_pre.png',W=3); p.close()
