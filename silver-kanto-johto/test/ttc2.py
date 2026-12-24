from h import *
import sys
rom=sys.argv[2] if len(sys.argv)>2 else ROM
p=H(rom=rom); g=p.g
g.poke(0xD570,int(sys.argv[1],16))
v=g.peek(0xD773,1)[0]; g.poke(0xD773,v&~0x10)
g.press('S',4,60)
for k in range(2): g.press('D',8,30)
g.press('A',8,120); g.press('A',8,90)
for k in range(12): g.wait(5); p.snap()
from PIL import Image
out=Image.new('RGB',(6*160,2*64))
for k,im in enumerate(p.ims[:12]): out.paste(im.crop((0,80,160,144)),((k%6)*160,(k//6)*64))
out.resize((out.width*2,out.height*2),Image.NEAREST).save('tcb_%s.png'%sys.argv[1]); p.close()
