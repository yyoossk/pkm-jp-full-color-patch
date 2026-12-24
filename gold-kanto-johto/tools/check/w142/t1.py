import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from talk import T, flag
from PIL import Image
import os
os.makedirs('/tmp/w131',exist_ok=True)
def sheet(ps,out):
    im=Image.new('RGB',(160*min(6,len(ps)),144*((len(ps)+5)//6)))
    for k,p in enumerate(ps): im.paste(Image.open(p),((k%6)*160,(k//6)*144))
    im.save(out)
which=sys.argv[1]
t=T(which); g=t.g; ps=[]
def sh(): ps.append(t.s())
if which=='stairs':
    for (grp,num,x,y) in [(26,26,26,2),(26,27,26,2),(26,35,9,2),(25,10,26,2)]:
        t.tp(grp,num,x,y); sh()
        g.down('U'); g.wait(40); g.up('U'); g.wait(80); sh()
        print((grp,num),'->',g.peek(0xD9C6,4))
if which=='nurse':
    t.tp(26,33,4,14); t.face('L'); sh(); g.press('A',4,60); sh()
    for i in range(14): g.press('A',4,30); g.wait(10); sh()
if which=='report':
    t.tp(26,29,24,7); t.face('U'); g.press('A',4,60); sh()
    for i in range(6): g.press('A',4,40); sh()
sheet(ps,'/tmp/w142/%s.png'%which); t.done()
