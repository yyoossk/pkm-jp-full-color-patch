import os as _os, sys as _sys
HERE=_os.path.dirname(_os.path.abspath(__file__)); GREEN=_os.path.dirname(_os.path.dirname(HERE))
_sys.path.insert(0, _os.path.join(GREEN,'devenv','harness','python'))
import sys
from gr import GR
from PIL import Image
rom,out=sys.argv[1],sys.argv[2]
g=GR(rom); ims=[]
def S():
    g.shot(_os.path.join(HERE,'st','b.png')); ims.append(Image.open(_os.path.join(HERE,'st','b.png')).copy())
g.wait(400)
for i in range(6): g.press('S',4,60)
S()
seq=[]
for i in range(140):
    if i in (40,41,70,71): g.press('D',4,20)
    g.press('A',4,24)
    if i%10==0: S()
for i in range(10): g.press('B',4,30)
g.wait(120); S(); g.save_state(out)
print(g.peek(0xd35e,1), g.pc())
g.close()
W=Image.new('RGB',(168*8,152*((len(ims)+7)//8)),'white')
for i,im in enumerate(ims): W.paste(im,((i%8)*168,(i//8)*152))
W.save(_os.path.join(HERE,'st','boot.png'))
