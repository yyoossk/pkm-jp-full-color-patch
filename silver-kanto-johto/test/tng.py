import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'sameboy-harness','python'))
from gr import GR
from PIL import Image
rom=sys.argv[1]; out=sys.argv[2]
g=GR(rom); ims=[]
g.wait(600)
for i in range(260):
    g.press('A' if i%3 else 'S',4,20)
    if i%13==0: g.shot('/tmp/ng_%d.png'%i); ims.append(Image.open('/tmp/ng_%d.png'%i).copy())
print(g.pc())
W=10; sh=Image.new('RGB',(W*160,((len(ims)+W-1)//W)*144))
for k,im in enumerate(ims): sh.paste(im,((k%W)*160,(k//W)*144))
sh.save(out); g.close()
