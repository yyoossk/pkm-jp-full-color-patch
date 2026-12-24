import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'sameboy-harness','python'))
from gr import GR
from PIL import Image
ROM=os.path.join(SK,'build','銀カントー＆ジョウト.gbc')
g=GR(ROM)
g.wait(600)
for i in range(6): g.press('S',4,60)
ims=[]
for i in range(300):
    g.press('A',4,30)
    if i%15==0:
        g.shot('/tmp/s.png'); ims.append(Image.open('/tmp/s.png').copy())
        print(i,g.peek(0xD9C6,4),flush=True)
g.save_state(os.path.join(os.path.dirname(os.path.abspath(__file__)),'work','ng1.st'))
W=8; sh=Image.new('RGB',(160*W,144*((len(ims)+W-1)//W)))
for k,im in enumerate(ims): sh.paste(im,((k%W)*160,(k//W)*144))
sh.save('ng1.png'); g.close()
